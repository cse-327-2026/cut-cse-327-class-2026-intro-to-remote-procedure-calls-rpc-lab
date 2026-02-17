import grpc
import gateway_pb2
import gateway_pb2_grpc

def main():
    channel = grpc.insecure_channel("localhost:50070")
    stub = gateway_pb2_grpc.GatewayServiceStub(channel)

    for msg in stub.StreamTopic(gateway_pb2.StreamTopicRequest(topic="cpu")):
        print(msg.seq, msg.line)

if __name__ == "__main__":
    main()
