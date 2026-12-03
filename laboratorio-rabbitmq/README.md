# Laboratório RabbitMQ com Docker

Laboratório prático para demonstrar o funcionamento de um middleware de mensageria utilizando RabbitMQ, Python e Docker Compose.

## Objetivo

Compreender como aplicações podem se comunicar de forma assíncrona por meio de um message broker, utilizando o RabbitMQ como intermediário.

## Tecnologias utilizadas

- Python
- RabbitMQ
- Pika
- Docker
- Docker Compose

## Arquitetura

Producer → RabbitMQ → Consumer

O Producer publica uma solicitação de matrícula.
O RabbitMQ recebe e encaminha a mensagem para a fila.
O Consumer consome a mensagem e simula o processamento da matrícula.

## Pré-requisitos

- Docker instalado
- Docker Compose
- Git

## Configuração

Clone o repositório:

```bash
git clone https://github.com/SEU-USUARIO/laboratorio-rabbitmq.git
cd laboratorio-rabbitmq
```

Configure as variáveis de ambiente no arquivo `.env`.

## Executando o laboratório

Inicie o RabbitMQ:

```bash
docker compose up -d rabbitmq
```

Inicie o Consumer:

```bash
docker compose --profile apps up -d consumer
```

Envie uma mensagem pelo Producer:

```bash
docker compose --profile apps run --rm producer "Pedro"
```

## Acompanhando o processamento

Visualize os logs do Consumer:

```bash
docker compose logs -f consumer
```

Acesse o painel de administração:

http://localhost:15672

Porta AMQP: 5672  
Porta Management: 15672

## Teste de desacoplamento

1. Pare o Consumer.
2. Envie uma mensagem pelo Producer.
3. Consulte a fila `matriculas` no painel.
4. Inicie novamente o Consumer.
5. Observe o processamento da mensagem armazenada.

## Encerrando o laboratório

```bash
docker compose down
```

Para remover também os dados persistidos:

```bash
docker compose down -v
```

## Conceitos demonstrados

- Middleware e mensageria
- Comunicação assíncrona
- Producer e Consumer
- Exchanges e Queues
- Routing Key
- ACK e NACK
- Docker Compose

## Referências

- https://www.rabbitmq.com/tutorials
- https://www.rabbitmq.com/docs/management
