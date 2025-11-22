#!/usr/bin/env python3
"""Example usage bundled within the package for documentation/testing."""

from __future__ import annotations

import os
import time

from wechat_oa_api_mcp.client.sdk import MCPTransportError, WeChatMcpClient


def main():
    app_id = os.getenv("WECHAT_APPID")
    app_secret = os.getenv("WECHAT_APPSECRET")

    if not app_id or not app_secret:
        print("请设置环境变量 WECHAT_APPID 和 WECHAT_APPSECRET 后再运行示例。")
        return

    client = WeChatMcpClient("http://localhost:8000")
    token = client.get_access_token(app_id, app_secret)
    if not token.get("success"):
        print(f"Failed to fetch token: {token.get('error_msg')}")
        return

    access_token = token["access_token"]
    draft = client.create_draft(
        access_token=access_token,
        image_url="https://example.com/image.jpg",
        title=f"Demo Article - {time.strftime('%Y-%m-%d %H:%M')}",
        content="<p>Demo content rendered via MCP.</p>",
    )
    print("Create draft result:", draft)
    if not draft.get("success"):
        return

    draft_media_id = draft.get("draft_media_id")
    image_media_id = draft.get("image_media_id")

    publish = client.publish_draft(access_token, draft_media_id)
    print("Publish result:", publish)

    delete_draft = client.delete_draft(access_token, draft_media_id)
    print("Delete draft result:", delete_draft)

    if image_media_id:
        delete_material = client.delete_material(access_token, image_media_id)
        print("Delete material result:", delete_material)


def run():
    try:
        main()
    except MCPTransportError as exc:
        print(f"Unable to talk to MCP server: {exc}")


if __name__ == "__main__":
    run()
