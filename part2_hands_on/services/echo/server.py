from concurrent import futures
import grpc
import echo_pb2
import echo_pb2_grpc

class EchoServicer(echo_pb2_grpc.EchoServiceServicer):
    def Echo(self, request, context):
        print(f"[echo] received: {request.message}")
        return echo_pb2.EchoResponse(message=request.message)
    
    def StreamEcho(self, request_iterator, context):
        for req in request_iterator:
            print(f"[echo] stream received: {req.message}")
            yield echo_pb2.EchoResponse(message=req.message.upper())

def serve(port: int = 50051):
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=4))
    echo_pb2_grpc.add_EchoServiceServicer_to_server(EchoServicer(), server)
    server.add_insecure_port(f"[::]:{port}")
    server.start()
    print(f"[echo] listening on :{port}")
    server.wait_for_termination()



if __name__=="__main__":
    serve()
