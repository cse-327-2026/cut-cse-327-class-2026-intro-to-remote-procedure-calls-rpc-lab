import grpc
import helloworld_pb2
import helloworld_pb2_grpc

def run():
    print("Will try to greet the world . . .")
    with grpc.insecure_channel("localhost:50051") as channel:
        stub = helloworld_pb2_grpc.GreeterStub(channel)
        response = stub.SayHello(helloworld_pb2.HelloRequest(name="Soultans of Swing"))
        print(f"Client received response --> {response}")




if __name__=="__main__":
    run()