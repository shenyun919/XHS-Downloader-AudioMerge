# Modified by shenyun919 (2026-12-02): automatic audio track merging.
# Original work: XHS-Downloader by JoeanAmier (GPL-3.0).
import json

from source.expansion import Namespace
from .request import Html

__all__ = ["Video"]


class Video:
    VIDEO_LINK = (
        "video",
        "consumer",
        "originVideoKey",
    )
    AUDIO_LINK = "video.mediaV2"

    @classmethod
    def deal_video_link(
        cls,
        data: Namespace,
        preference="resolution",
    ):
        return cls.generate_video_link(data) or cls.get_video_link(data, preference)

    @classmethod
    def generate_video_link(cls, data: Namespace) -> list:
        return (
            [Html.format_url(f"https://sns-video-bd.xhscdn.com/{t}")]
            if (t := data.safe_extract(".".join(cls.VIDEO_LINK)))
            else []
        )

    @classmethod
    def get_video_link(
        cls,
        data: Namespace,
        preference="resolution",
    ) -> list:
        if not (items := cls.get_video_items(data)):
            return []
        match preference:
            case "resolution":
                items.sort(key=lambda x: x.height)
            case "bitrate":
                items.sort(key=lambda x: x.videoBitrate)
            case "size":
                items.sort(key=lambda x: x.size)
            case _:
                raise ValueError(f"Invalid video preference value: {preference}")
        return [b[0]] if (b := items[-1].backupUrls) else [items[-1].masterUrl]

    @staticmethod
    def get_video_items(data: Namespace) -> list:
        keys = data.safe_extract("video.media.stream").__dict__.keys()
        items = []
        for key in keys:
            item = data.safe_extract(f"video.media.stream.{key}", [])
            items.extend(item)
        return items

    @classmethod
    def deal_audio_link(cls, data: Namespace) -> str | None:
        """从 video.mediaV2 中提取分离音频流的下载地址。"""
        raw = data.safe_extract(cls.AUDIO_LINK)
        if raw is not None and not isinstance(raw, str):
            raw = getattr(raw, "_value", raw)
        if not isinstance(raw, str) or not raw:
            return None
        try:
            info = json.loads(raw)
        except Exception:
            return None
        items = (info.get("audio_stream") or {}).get("AAC")
        if not isinstance(items, list):
            return None
        items = [
            i
            for i in items
            if isinstance(i, dict) and (i.get("master_url") or i.get("masterUrl"))
        ]
        if not items:
            return None
        item = max(items, key=lambda x: x.get("size") or 0)
        return item.get("master_url") or item.get("masterUrl")
