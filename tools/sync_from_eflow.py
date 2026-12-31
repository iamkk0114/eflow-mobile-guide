"""把 eflow repo 的 docs/mobile-enroll-guide.html 轉成這個網站的 index.html。

eflow 是給各公司安裝的產品，文件不能寫特定公司的網址（eflow 的 D19），所以那邊寫「正式網址請問管理員」；
這個公開網站是竣百自己用的，同步時換成正式網址，並加上網站上方的選單。

用法：python3 tools/sync_from_eflow.py <eflow 的 docs/mobile-enroll-guide.html> 
寫出 index.html。任何一處找不到就停下來（代表 eflow 那邊的文字改了，要更新下面的對照）。
"""
import sys
from pathlib import Path

URL = "https://junbai.cc"

# 每個分頁最上面的教學影片（YouTube 不公開）。影片裡有正式網址，所以只放在這個網站，不放 eflow。
# 換影片時改這裡的代碼再同步。
VIDEOS = [
    # 分頁 id, YouTube 影片代碼, 標題, 長度, 是否直式
    ("android", "XpQ8bvjYi10", "安卓手機註冊教學", "1 分 20 秒", True),
    ("iphone", "sHJl5JeaVeQ", "iPhone 註冊教學", "1 分 24 秒", True),
    ("pc", "HJ_3bmCUzdw", "電腦 Chrome 登入教學", "1 分 18 秒", False),
]


def video_box(vid: str, title: str, length: str, tall: bool) -> str:
    return (
        '<div class="box video">\n'
        f"  <h3>🎬 {title}影片（{length}，沒有聲音）</h3>\n"
        f'  <div class="vframe{" tall" if tall else ""}"><iframe src="https://www.youtube-nocookie.com/embed/{vid}?rel=0"'
        f' title="{title}影片" loading="lazy" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen'
        ' referrerpolicy="strict-origin-when-cross-origin"></iframe></div>\n'
        f'  <p class="muted">不能播放時，請<a href="https://youtu.be/{vid}" target="_blank" rel="noopener">在 YouTube 開啟</a>。'
        "文字步驟在下面。</p>\n"
        "</div>\n"
    )


REPLACE = [
    ("正式網址請問管理員。", f"正式網址是 <strong>{URL}</strong>，建議加到書籤。"),
    ("電腦請直接開正式網址的登入頁（建議加到書籤）", f"電腦請直接開正式網址 <strong>{URL}</strong>（建議加到書籤）"),
    ("註冊好之後，以後一律從正式網址登入，不要再點這個連結。</div>",
     f"註冊好之後，以後一律從正式網址 <strong>{URL}</strong> 登入，不要再點這個連結。</div>"),
    ("在網址列輸入<strong>正式網址</strong>（不要用註冊連結；正式網址請問管理員）",
     f"在網址列輸入<strong>正式網址 {URL}</strong>（不要用註冊連結）"),
    ("您實際看到的名稱與網址，以管理員給的連結為準；按鈕與訊息文字相同。",
     "您實際看到的名稱，以管理員給的連結為準；正式網址見上方。按鈕與訊息文字相同。"),
    ("    <li>手機已設定<strong>螢幕鎖定</strong>",
     f"    <li><strong>正式網址</strong>：{URL}（註冊好之後，手機和電腦都從這裡登入）。</li>\n    <li>手機已設定<strong>螢幕鎖定</strong>"),
    # 網站上方的選單（三頁共用；另外兩頁的樣式在 site.css）
    ("</style>",
     ".sitenav{position:sticky;top:0;z-index:20;background:#fff;border-bottom:1px solid #e2e5ea}\n"
     ".sitenav div{max-width:920px;margin:0 auto;display:flex;gap:4px;padding:6px 12px;overflow-x:auto}\n"
     ".sitenav a{white-space:nowrap;padding:8px 12px;border-radius:10px;text-decoration:none;color:#1f2430;font-weight:600}\n"
     ".sitenav a.on{background:#fdf1e1;color:#a85f00}\n"
     ".sitenav ~ main .tabbar{top:52px}\n"
     ".video{text-align:center}\n"
     ".vframe{position:relative;width:100%;aspect-ratio:16/9;margin:8px auto;border-radius:12px;overflow:hidden;background:#1b1d22}\n"
     ".vframe.tall{max-width:300px;aspect-ratio:9/16}\n"
     ".vframe iframe{position:absolute;inset:0;width:100%;height:100%;border:0}\n</style>"),
    ("<body>\n",
     '<body>\n<nav class="sitenav"><div><a href="index.html" class="on">註冊與安裝</a>'
     '<a href="usage.html">使用說明</a><a href="architecture.html">系統架構</a></div></nav>\n'),
]


def main(src: str) -> None:
    s = open(src, encoding="utf-8").read()
    for old, new in REPLACE:
        n = s.count(old)
        if n == 0:
            sys.exit(f"找不到：{old[:40]}…（eflow 的教學頁文字改了，請更新 tools/sync_from_eflow.py）")
        if old in ("</style>", "<body>\n") and n != 1:
            sys.exit(f"「{old.strip()}」出現 {n} 次，選單只能插一次，請更新 tools/sync_from_eflow.py")
        s = s.replace(old, new)
    for tab, vid, title, length, tall in VIDEOS:
        head = f'<section class="panel" id="{tab}">\n'
        if s.count(head) != 1:
            sys.exit(f"找不到分頁 {tab}，影片放不進去，請更新 tools/sync_from_eflow.py")
        s = s.replace(head, head + "\n" + video_box(vid, title, length, tall))
    if "請問管理員" in s:
        sys.exit("還有「請問管理員」沒換成正式網址，請更新 tools/sync_from_eflow.py")
    (Path(__file__).resolve().parent.parent / "index.html").write_text(s, encoding="utf-8")
    print("已寫出 index.html")


if __name__ == "__main__":
    main(sys.argv[1])
