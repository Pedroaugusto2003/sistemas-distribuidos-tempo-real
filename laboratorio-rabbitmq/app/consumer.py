
import os
import json
import time
import pika

host = os.getenv("RABBITMQ_HOST", "rabbitmq")
user = os.getenv("RABBITMQ_USER")
password = os.getenv("RABBITMQ_PASS")

credentials = pika.PlainCredentials(user, password)

connection = pika.BlockingConnection(
    pika.ConnectionParameters(
        host=host,
        credentials=credentials
    )
)

channel = connection.channel()

channel.exchange_declare(
    exchange="academico.direct",
    exchange_type="direct",
    durable=True
)

channel.queue_declare(
    queue="matriculas",
    durable=True
)

channel.queue_bind(
    exchange="academico.direct",
    queue="matriculas",
    routing_key="matricula.solicitada"
)

channel.basic_qos(prefetch_count=1)


def processar(ch, method, properties, body):
    try:
        solicitacao = json.loads(body.decode("utf-8"))

        print("\n[CONSUMER] Nova solicitacao recebida!")
        print(f"ID: {solicitacao['id']}")
        print(f"Aluno: {solicitacao['aluno']}")
        print(f"Disciplina: {solicitacao['disciplina']}")
        print(f"Operacao: {solicitacao['operacao']}")

        time.sleep(5)

        print("[CONSUMER] Matricula processada com sucesso!")

        ch.basic_ack(
            delivery_tag=method.delivery_tag
        )

    except Exception as erro:
        print(f"[CONSUMER] Erro no processamento: {erro}")

        ch.basic_nack(
            delivery_tag=method.delivery_tag,
            requeue=False
        )


channel.basic_consume(
    queue="matriculas",
    on_message_callback=processar,
    auto_ack=False
)

print("[CONSUMER] Aguardando solicitacoes de matricula...")

try:
    channel.start_consuming()

except KeyboardInterrupt:
    print("\n[CONSUMER] Encerrando aplicacao...")
    connection.close()

