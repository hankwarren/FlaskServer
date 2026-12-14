import multiprocessing as mp
import sqlalchemy as sa
import sqlalchemy.orm as so
from app import app, db

from workers.servo_worker import servo_worker
from workers.ranger_worker import ranger_worker
from workers.motor_worker import motor_worker

from app.models import User, Trip 

#frame_queue = mp.Queue(maxsize=1)
servo_queue = mp.Queue(maxsize=10)
ranger_queue = mp.Queue(maxsize=1)
motor_queue = mp.Queue(maxsize=5)

servo_proc = mp.Process(target=servo_worker, args=(servo_queue,), daemon=True)
ranger_proc = mp.Process(target=ranger_worker, args=(ranger_queue,), daemon=True)
motor_proc = mp.Process(target=motor_worker, args=(motor_queue,), daemon=True)

print(f'flaskserver: motor_queue defined here')

@app.shell_context_processor
def make_shell_context():
    return {'sa': sa, 'so': so,'db': db, 'User': User, 'Trip': Trip}
