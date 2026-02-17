import time
import grpc
import echo_pb2
import echo_pb2_grpc
import random

def generate():
    for i in range(8):
        yield echo_pb2.EchoRequest(message=f"event-{i}")
        time.sleep(random.uniform(0.1, 1.00))


def main():
    channel = grpc.insecure_channel("localhost:50051")
    stub = echo_pb2_grpc.EchoServiceStub(channel)

    for resp in stub.StreamEcho(generate()):
        print("Server Stream:", resp.message)


if __name__=="__main__":
    main()