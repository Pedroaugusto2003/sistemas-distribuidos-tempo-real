 
import os
import sys
import json
import uuid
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

channel.confirm_delivery()

solicitacao = {
    "id": str(uuid.uuid4()),
    "aluno": "Pedro",
    "disciplina": "Sistemas Distribuidos",
    "operacao": "solicitar_matricula"
}

if len(sys.argv) > 1:
    solicitacao["aluno"] = sys.argv[1]

mensagem = json.dumps(solicitacao, ensure_ascii=False)

channel.basic_publish(
    exchange="academico.direct",
    routing_key="matricula.solicitada",
    body=mensagem.encode("utf-8"),
    properties=pika.BasicProperties(
        delivery_mode=2,
        content_type="application/json"
    ),
    mandatory=True
)

print("[PRODUCER] Solicitacao enviada:")
print(json.dumps(solicitacao, indent=4, ensure_ascii=False))

connection.close()

