from concurrent import futures
import os
import grpc
import registry_pb2
import registry_pb2_grpc

# Comma-separated host:port list for telemetry instances
TELEMETRY_INSTANCES = os.getenv("TELEMETRY_INSTANCES", "localhost:50060,localhost:50061")

class RegistryServicer(registry_pb2_grpc.RegistryServiceServicer):
    def ListInstances(self, request, context):
        
        name = request.service_name
        
        print(f"List instances Request Received for service -> {name}")

        if name != "telemetry":
            return registry_pb2.InstanceList(instances=[])
        
        inst = []
        for hp in TELEMETRY_INSTANCES.split(","):
            hp = hp.strip()
            if hp:
                inst.append(registry_pb2.Instance(hostport=hp))
        return registry_pb2.InstanceList(instances=inst)

def serve(port: int = 50080):
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=5))
    registry_pb2_grpc.add_RegistryServiceServicer_to_server(RegistryServicer(), server)
    server.add_insecure_port(f"[::]:{port}")
    server.start()
    print(f"[registry] listening on :{port} telemetry={TELEMETRY_INSTANCES}")
    server.wait_for_termination()

if __name__ == "__main__":
    serve()
