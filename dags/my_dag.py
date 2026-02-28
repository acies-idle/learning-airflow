# from airflow.sdk import dag, task
# from pendulum import datetime


# # Using decorater
# @dag(
#     schedule="@daily",
#     start_date=datetime(2025, 1, 1),
#     description="this dag does something",
#     tags=["example", "pendulum"],
#     max_consecutive_failed_dag_runs=3,
# )
# def my_dag():

#     @task
#     def my_task():
#         print("hello task from me")

#     my_task()


# my_dag()


# """
# Or another way define the dags
# """

# from airflow.sdk import DAG, task

# # context manager way ( by using DAG)
# with DAG(
#     schedule="@daily",
#     start_date=datetime(2025, 1, 1),
#     description="this dag does something",
#     tags=["example", "pendulum"],
#     max_consecutive_failed_dag_runs=3,
# ):

#     @task
#     def my_task():
#         print("hello task from me")


# my_task()


# from airflow.sdk import chain, dag, task
# from pendulum import datetime

# from airflow.providers.standard.operators.python import PythonOperator

# # def _a_task():
# #     print("hello from task A")


# # Using decorater
# # @dag(
# #     schedule="@daily",
# #     start_date=datetime(2025, 1, 1),
# #     description="this dag does something",
# #     tags=["example", "pendulum"],
# #     max_consecutive_failed_dag_runs=3,
# # )
# # def my_dag():

# #     # task_a = PythonOperator(task_id="task_a", python_callable=_a_task)
# #     # or
# #     @task
# #     def _a_task():
# #         print("hello from task A")


# # my_dag()


#   def print_a():
#     print("hello from task A")


# def print_b():
#     print("hello from task B")


# def print_c():
#     print("hello from task C")


# def print_d():
#     print("hello from task D")


# def print_e():
#     print("hello from task E")


default_args = {
    "retries": 3,
}


# @dag(
#     "my_dag",
#     start_date=datetime(2025, 1, 1),
#     default_args=default_args,
#     description="A simple tutorial DAG",
#     tags=["data_science"],
#     schedule="@daily",
# )
# def my_dag():

#     task_a = PythonOperator(task_id="task_a", python_callable=print_a)
#     task_b = PythonOperator(task_id="task_b", python_callable=print_b)
#     task_c = PythonOperator(task_id="task_c", python_callable=print_c)
#     task_d = PythonOperator(task_id="task_d", python_callable=print_d)
#     task_e = PythonOperator(task_id="task_e", python_callable=print_e)

#     chain(task_a, [task_b, task_c], [task_d, task_e])


from airflow.sdk import chain, dag, task
from pendulum import datetime


@dag(
    "my_dag",
    start_date=datetime(2025, 1, 1),
    default_args=default_args,
    description="A simple tutorial DAG",
    tags=["data_science"],
    schedule="@daily",
)
def my_dag():

    @task
    def task_a():
        print("hello from task A")

    @task
    def task_b():
        print("hello from task B")

    @task
    def task_c():
        print("hello from task C")

    @task
    def task_d():
        print("hello from task D")

    @task
    def task_e():
        print("hello from task E")

    # a = task_a()
    # a >> task_b() >> task_c()
    # a >> task_d() >> task_e()

    # or
    chain(task_a(), [task_b(), task_c()], [task_d(), task_e()])


my_dag()
