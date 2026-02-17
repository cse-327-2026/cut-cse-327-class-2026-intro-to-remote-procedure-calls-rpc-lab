from concurrent import futures
import os
import grpc
import gateway_pb2
import gateway_pb2_grpc
import telemetry_pb2
import telemetry_pb2_grpc
import itertools
import registry_pb2
import registry_pb2_grpc

# TELEMETRY_ADDR = os.getenv("TELEMETRY_ADDR", "localhost:50060")
REGISTRY_ADDR = os.getenv("REGISTRY_ADDR", "localhost:50080")
_rr = itertools.cycle([0])  # placeholder until we load instances
_last_instances = []

class GatewayServicer(gateway_pb2_grpc.GatewayServiceServicer):
    def StreamTopic(self, request, context):

        # Ask registry for telemetry instances
        reg_ch = grpc.insecure_channel(REGISTRY_ADDR)
        reg = registry_pb2_grpc.RegistryServiceStub(reg_ch)
        lst = reg.ListInstances(registry_pb2.ServiceQuery(service_name="telemetry"))
        instances = [x.hostport for x in lst.instances]
        if not instances:
            context.abort(grpc.StatusCode.UNAVAILABLE, "No telemetry instances found")
        
        telemetry_addr = pick_instance(instances)

        topic = request.topic or "default"
        channel = grpc.insecure_channel(telemetry_addr)
        # # Gateway becomes a client of TelemetryService
        # channel = grpc.insecure_channel(TELEMETRY_ADDR)
        stub = telemetry_pb2_grpc.TelemetryServiceStub(channel)

        print(f"[gateway] request received for topic: {request.topic}")

        sub_req = telemetry_pb2.SubscribeRequest(topic=topic, max_events=15, interval_ms=150)
        for evt in stub.Subscribe(sub_req):
            yield gateway_pb2.StreamTopicResponse(
                seq=evt.seq,
                line=f"[{evt.topic}] {evt.payload}"
            )


def pick_instance(instances):
    # Round - robin over vurrent list:
    global _rr, _last_instances
    if instances != _last_instances:
        _last_instances = instances
        _rr = itertools.cycle(range(len(instances)))
    idx = next(_rr)
    return instances[idx]

def serve(port: int = 50070):
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    gateway_pb2_grpc.add_GatewayServiceServicer_to_server(GatewayServicer(), server)
    server.add_insecure_port(f"[::]:{port}")
    server.start()
    print(f"[gateway] listening on :{port}")
    server.wait_for_termination()

if __name__ == "__main__":
    serve()
