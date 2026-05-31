# Minecraft Server — Auto Monitor

## Live Stats
| Metric | Value |
|--------|-------|
| CPU Usage | 6.82% |
| RAM Usage | 2.732GiB / 14.98GiB |
| RAM Percent | 18.24% |
| Unique Players | 1 |
| Last Updated | 2026-05-31 06:05 |

## Stack
- Docker + Paper minecraft-server
- Python automation scripts
- Gmail SMTP alerts
- SQLite player tracking
- Cron scheduled backups

## Scripts
| Script | Purpose |
|--------|---------|
| deploy.py | Deploy and verify server |
| watchdog.py | Auto-restart on crash |
| backup.py | Scheduled world backup |
| monitor.py | Player join/leave tracking |
| stats.py | Daily email digest |
| readme_gen.py | Auto-update this README |
