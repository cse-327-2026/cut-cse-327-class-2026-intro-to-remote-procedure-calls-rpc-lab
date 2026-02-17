## Student Worksheet (step-by-step)

> **Submission for today:** a working repo with the required scripts and proofs (screenshots/logs).
> **Next week assignment:** docker-compose submission.

### Part A — Setup

1. Create folder `grpc-lab/` and a Python venv
2. Install dependencies:

```bash
pip install grpcio grpcio-tools protobuf
```

✅ **Checkpoint A:** `python -c "import grpc; print(grpc.__version__)"` prints a version.

---

### Part B — Unary RPC (Echo)

1. Create `proto/echo.proto` with:

* package `echo`
* service `EchoService`
* rpc `Echo(EchoRequest) returns (EchoResponse)`
* request/response messages with `message` field

2. Generate stubs:

```bash
python -m grpc_tools.protoc -I proto --python_out=. --grpc_python_out=. proto/echo.proto
```

✅ **Checkpoint B1:** you see `echo_pb2.py` and `echo_pb2_grpc.py`.

3. Implement server in `services/echo/server.py`

* listen on `:50051`
* implement `Echo` to return same message

4. Implement client in `client/echo_client.py`

* connect to `localhost:50051`
* call `Echo("Hello RPC")`

✅ **Checkpoint B2:** running server + client prints the echoed reply.

**Deliverable:** paste terminal output of server and client into your notes.

---

### Part C — Streaming RPC

1. Extend `EchoService` with a new RPC:

* `StreamEcho(stream EchoRequest) returns (stream EchoResponse)`

2. Regenerate stubs.

✅ **Checkpoint C1:** No import errors, and server runs.

3. Implement `StreamEcho` on server:

* for each incoming request, respond with uppercase

4. Implement `client/stream_client.py`:

* send 8 messages over time
* print every server response

✅ **Checkpoint C2:** you see uppercase responses like `EVENT-0`, `EVENT-1`, …

**Short question:**
What changes (conceptually) when switching from unary to streaming?

---

### Part D — Microservices chaining (Telemetry → Gateway)

1. Create `proto/telemetry.proto` with:

* `TelemetryService.Subscribe(SubscribeRequest) returns (stream TelemetryEvent)`
* fields: topic, max_events, interval_ms
* event: seq, topic, payload

2. Generate stubs.

3. Implement Telemetry server in `services/telemetry/server.py`

* listen on `:50060`
* stream `max_events` events every `interval_ms`

4. Create `proto/gateway.proto` with:

* `GatewayService.StreamTopic(StreamTopicRequest) returns (stream StreamTopicResponse)`

Generate stubs.

5. Implement Gateway server in `services/gateway/server.py`

* listen on `:50070`
* when client calls `StreamTopic(topic)`, gateway calls telemetry `Subscribe(topic)`
* gateway transforms each telemetry event into a printable line

6. Implement `client/gateway_client.py`

* connects to gateway
* prints lines as they arrive

✅ **Checkpoint D:** Running telemetry + gateway + client prints a stream of topic events.

**Deliverable:** show output for topic `"cpu"`.

---

### Part E — Service discovery + load balancing (mini-registry)

1. Create `proto/registry.proto`:

* `RegistryService.ListInstances(ServiceQuery) returns (InstanceList)`
* query: `service_name`
* list: repeated `Instance(hostport)`

Generate stubs.

2. Implement registry server in `services/registry/server.py`

* listen on `:50080`
* reads env var `TELEMETRY_INSTANCES="localhost:50060,localhost:50061"`
* returns those instances when `service_name == "telemetry"`

✅ **Checkpoint E1:** When asked for `telemetry`, registry returns 2 instances.

3. Modify telemetry server to accept `--port` so you can run two instances.

Run:

```bash
python services/telemetry/server.py --port 50060
python services/telemetry/server.py --port 50061
```

4. Modify gateway:

* instead of hardcoding telemetry address,
* it calls the registry to list instances,
* chooses one instance using round-robin or random,
* then streams from that instance.

✅ **Checkpoint E2:** Client still works, and logs show gateway sometimes uses different telemetry instances.

**Deliverable:** explain (1–2 sentences) what “client-side load balancing” means.

---

### Part F — Reflection Questions (short)

1. Name two failure modes of RPC that don’t exist in local function calls.
2. Why do retries require idempotency?
3. In today’s lab, where did “service discovery” happen?

---

### What to submit today (lab participation)

* Your repo folder (or git repo)
* A short text file `LAB_NOTES.md` containing:

  * outputs for each checkpoint
  * answers to Part F
