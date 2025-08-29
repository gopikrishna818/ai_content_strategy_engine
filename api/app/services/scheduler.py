from apscheduler.schedulers.background import BackgroundScheduler

_scheduler = None

def job_heartbeat():
    print("[scheduler] heartbeat")

def start_scheduler():
    global _scheduler
    if _scheduler: return
    _scheduler = BackgroundScheduler(daemon=True)
    _scheduler.add_job(job_heartbeat, 'interval', minutes=5, id='heartbeat')
    _scheduler.start()
