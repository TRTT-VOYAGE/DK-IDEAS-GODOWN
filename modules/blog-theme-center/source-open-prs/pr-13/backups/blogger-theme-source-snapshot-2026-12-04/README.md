# Blogger theme source snapshot — 2026-12-04

Status: **GitHub source backup — NOT a live Blogger export**

Repository: `TRTT-VOYAGE/TRTTVOYAG-BLOG-THEME-DESIGH-TEST-AND-DAILY-UPDATE-CENTER`
Source branch: `main`
Backup branch: `backup/blogger-theme-source-snapshot-20261204`
Snapshot date: 2026-12-04

This snapshot preserves byte-for-byte copies of the three Diamond Horizon theme candidates that were present in the GitHub `main` branch at snapshot time. It does **not** establish which theme is currently installed on the live Blogger site.

| Source file | Source blob SHA | Source size (bytes) |
|---|---|---:|
| `blogger/theme/TRTT-Voyage-Diamond-Horizon.xml` | `943c55e5dd7c8555dc8d55f141370f818b5bb472` | 56965 characters |
| `blogger/theme/TRTT-Voyage-Diamond-Horizon-Gen2-Mobile-Search.xml` | `55cbba0b33136bf5bb3aa9ba98e4e3de3d3a12b7` | 60003 characters |
| `blogger/theme/TRTT-Voyage-Diamond-Horizon-Sovereign-OS.xml` | `dc1ce46bdbcf3e188480791431ab53c73f87adb4` | 70151 characters |

## Live-site backup still required

To create the authoritative live rollback backup, export the current theme from Blogger:
**Blogger → Theme → (⋮) → Backup → Download**.

Then add the downloaded XML separately as, for example, `backups/live-blogger-theme-export-YYYY-MM-DD.xml`, with the export date and a SHA-256 checksum. Do not label any candidate above as the live theme until it is compared with that export.

No Blogger theme import, live page/layout change, post edit, publication, DNS change or deployment was performed by this snapshot.
