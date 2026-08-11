from airflow.providers.telegram.hooks.telegram import TelegramHook

def send_telegram_failure_message(context):
    hook = TelegramHook(
        token='<8569526348:AAFjfkpLRSvhX7CsoE3qJ1tcItdQFwjjOjk>',
        chat_id='<12345>'
    )
    
    dag_id = context['dag'].dag_id
    run_id = context['run_id']
    task_id = context.get('task_instance', {}).task_id if 'task_instance' in context else 'unknown'
    
    message = (
        f"❌ Ошибка в DAG: {dag_id}\n"
        f"Запуск: {run_id}\n"
        f"Задача: {task_id}\n"
        f"Статус: FAILED"
    )
    
    hook.send_message({
        'chat_id': '<ТВОЙ_CHAT_ID>',
        'text': message
    })
