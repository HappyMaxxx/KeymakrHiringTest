# Task 2: Automation and integration with external API

This module is used for asynchronous loading of user data from an external API and saving it to a local file. The module refers to https://jsonplaceholder.typicode.com/users.

## Technologies

FastAPI, Celery, Redis, httpx.

## Starting the module

To start the module, you need to run the `docker-compose` file. To do this, execute the command:

```bash
docker-compose up --build
```

## Stopping the module

To stop the module, execute the command:

```bash
docker-compose down
```

## Using the module

1. Sending a request to an external API

The user must send a POST request to the service via the /fetch endpoint. This endpoint launches a background task and returns a response in the form of `{"task_id": "uuid-string"}`.

2. Checking the task status

The user must send a GET request via the endpoint `/status/{task_id}`. The `task_id` parameter was obtained in the previous step.

Example response:

```json
{
  "status": "SUCCESS",
  "result": {
    "saved": 10
  }
}
```

Possible statuses:

- PENDING — waiting or executing.
- SUCCESS — the users.csv file has been successfully created.
- FAILURE — an error has occurred (e.g., network issues).

## `users.csv` file

The data in the `users.csv` file is stored in the format id,name,email. The file contains a header and 10 user records.

## Possible problems

The `users.csv` file may not appear on your computer even after a successful API request because the service is running in a Docker container. Make sure that `volumes` is configured in the `docker-compose.yaml` file:

```yaml
services:
  worker:
    volumes:
      - .:/app
```
