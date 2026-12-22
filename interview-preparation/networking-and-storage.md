# Networking And Storage

[Read the original saved chapter for context and prerequisites](../references/saved-course/lessons/08.md)

Practice explaining this question in your own words.

### Start with the client

### Start with the client

A port identifies a listening service. An IP address identifies a network interface. DNS translates a name to an address. Inside the API container, localhost reaches only the API's network namespace. The name redis points to the Redis service on the same user-defined network.

```mermaid
flowchart LR
    A[Windows browser] -->|127.0.0.1 port 8000| B[FastAPI]
    B -->|redis port 6379| C[Redis]
```

The built-in default bridge has limited automatic name discovery. A user-defined bridge supplies DNS for named containers. Publishing one API port lets a browser enter the network. Redis needs no published host port for this example.


On an ordinary bridge network, localhost means the machine or container running the client. A service name gives another container a stable address even if its IP changes.

```powershell
docker network create d08-net
docker run -d --name d08-cache --network d08-net redis:7-alpine
docker network inspect d08-net
docker run --rm --network d08-net redis:7-alpine redis-cli -h d08-cache ping
```

Expect PONG once Redis is ready. The second container runs only a client. Docker DNS translates d08-cache into the server's address.

**Break it deliberately** • Replace d08-cache with localhost in the last command. The client looks inside its own container and normally gets connection refused. Restore the server name.
