# SPIDER OSINT Workstation — Chrome Profile & Bootstrap

- **Human User Data Directory:** `D:\SPIDER_LOCAL\browser\human`
- **Verified Profile Path (`chrome://version`):** `D:\SPIDER_LOCAL\browser\human\Default`
- **Chrome Version:** `158.0.8127.108 (Official Build) (64-bit)`
- **Desktop Shortcut:** `C:\Users\Acer\OneDrive - actvn.edu.vn\Desktop\SPIDER OSINT Workstation.lnk`
- **Agent User Data Directory (Prepared Only):** `D:\SPIDER_LOCAL\browser\agent` (not launched; isolated from human profile)

## Shortcut Arguments
```text
"C:\Program Files\Google\Chrome\Application\chrome.exe" --user-data-dir="D:\SPIDER_LOCAL\browser\human" --no-first-run --no-default-browser-check "file:///D:/PhanMem_Tools/SPIDER/workstation/dashboard/index.html"
```

## Applied Settings (via Chrome Official Settings UI)
- Profile name: `SPIDER OSINT Workstation`
- Bookmark bar: Always show (`bookmark_bar.show_on_all_tabs = true`, `show_tab_groups = true`)
- Safe Browsing: Standard Protection active (`safebrowsing.enabled = true`)
- Memory Saver: Active (`performance_tuning.high_efficiency_mode.state = 2` in `Local State`)
- Theme: Dark mode + Blue accent (`browser.theme.color_scheme2 = 2`)
- Google Sign-in / Sync: Disabled (`signin.allowed = false`, `signin.allowed_on_next_startup = false`)
- Default Site Permissions: Notifications, Location, Camera, Microphone set to `Block` (`2`)
- Remote Debugging: NOT enabled on shortcut
- Personal Chrome Profile (`%LOCALAPPDATA%\Google\Chrome\User Data`): Untouched
