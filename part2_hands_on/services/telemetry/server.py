from concurrent import futures
import time
import grpc
import telemetry_pb2
import telemetry_pb2_grpc


class TelemetryServicer(telemetry_pb2_grpc.TelemetryServiceServicer):
    def Subscribe(self, request, context):
        topic = request.topic or "default"
        max_events = request.max_events or 20
        interval = (request.interval_ms or 200) / 1000.0

        print(f"[telemetry] request received")

        for i in range(max_events):
            evt = telemetry_pb2.TelemetryEvent(
                seq = i,
                topic=topic,
                payload=f"{topic}:value={i}"
            )
            yield evt
            time.sleep(interval)

def serve(port: int = 50060):
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=5))
    telemetry_pb2_grpc.add_TelemetryServiceServicer_to_server(TelemetryServicer(), server)
    server.add_insecure_port(f"[::]:{port}")
    server.start()
    print(f"[telemetry] listening on :{port}")
    server.wait_for_termination()
    

if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=50060)
    args = ap.parse_args()
    serve(args.port)