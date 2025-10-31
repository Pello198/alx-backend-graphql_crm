CRONJOBS = [
    ('*/5 * * * *', 'crm.cron.log_crm_heartbeat'),
]
CRONJOBS = [
    ('0 */12 * * *', 'crm.cron.update_low_stock'),
]
INSTALLED_APPS = [
    # ... existing apps ...
    'django_celery_beat',
]
from celery.schedules import crontab

CELERY_BEAT_SCHEDULE = {
    'generate-crm-report': {
        'task': 'crm.tasks.generate_crm_report',
        'schedule': crontab(day_of_week='mon', hour=6, minute=0),
    },
}

CELERY_TIMEZONE = 'Africa/Nairobi'  # optional: adjust to your local timezone
