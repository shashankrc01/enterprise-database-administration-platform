from apscheduler.schedulers.background import (
    BackgroundScheduler
)

from app.jobs.backup_scheduler import (
    run_scheduled_backups
)

scheduler = BackgroundScheduler()

def start_scheduler():

    scheduler.add_job(
        run_scheduled_backups,
        trigger="interval",
        minutes=2,
        id="backup_job",
        replace_existing=True
    )

    scheduler.start()

    print(
        "Backup Scheduler Started"
    )