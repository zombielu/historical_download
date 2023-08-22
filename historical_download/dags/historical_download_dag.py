from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.bash_operator import BashOperator
from airflow.operators.docker_operator import DockerOperator
from airflow.operators.dummy_operator import DummyOperator

default_args = {
    'owner': 'airflow',
    'description': 'Use of the DockerOperator',
    'depend_on_past': False,
    'start_date': datetime(2023, 8, 1),
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 0
}

with DAG(
        dag_id='historical_download_dag',
        default_args=default_args,
        schedule_interval='@daily',
        catchup=False
) as dag:
    start_dag = DummyOperator(
        task_id='start_dag'
    )

    end_dag = DummyOperator(
        task_id='end_dag'
    )

    t1 = BashOperator(
        task_id='print_current_date',
        bash_command='date'
    )

    t2 = DockerOperator(
        task_id='download_docker_task',
        image='zeeon/historical_download',
        api_version='auto',
        auto_remove=True,
        command="echo hello",
        docker_url='tcp://docker-proxy:2375',
        network_mode="bridge"
    )

    t3 = BashOperator(
        task_id='print_success',
        bash_command='echo "success"'
    )

    start_dag >> t1 >> t2 >> t3 >> end_dag
