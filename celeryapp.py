from celery import Celery

app = Celery('tasks', broker='redis://localhost:6379/0')

app.conf.update(
    task_serializer='json',
    accept_content=['json'],
    result_serializer='json',
    timezone='UTC',
    enable_utc=True,
)

@app.task
def add(x, y):
    return x + y

@app.task
def multiply(x, y):
    return x * y

@app.task
def process_data(data):
    processed = [item.upper() for item in data]
    return processed

@app.task(bind=True)
def long_task(self):
    for i in range(10):
        self.update_state(state='PROGRESS', meta={'current': i, 'total': 10})
        import time
        time.sleep(1)
    return {'result': 'done'}

if __name__ == '__main__':
    app.start()
