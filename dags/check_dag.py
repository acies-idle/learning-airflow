from airflow.sdk import dag, task
from pendulum import datetime


@dag(
    dag_id="check_dag",
    schedule="@daily",
    description="DAG to check data",
    tags="DATA_ENGINERING",
)
def check_dag():

    @task.bash
    def create_file():
        return 'echo "Hi there!" >/tmp/dummy'

    @task.bash
    def check_file_exists():
        return "test -f /tmp/dummy"

    @task.python  # explicit as by defualt it will be python operator
    def read_file():
        print(open("/tmp/dummy", "rb").read())

    create_file() >> check_file_exists() >> read_file()


check_dag()
