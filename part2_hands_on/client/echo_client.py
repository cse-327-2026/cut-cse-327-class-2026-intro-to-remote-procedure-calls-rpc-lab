import grpc
import echo_pb2
import echo_pb2_grpc

def main():
    channel = grpc.insecure_channel("localhost:50051")
    stub = echo_pb2_grpc.EchoServiceStub(channel)

    message_lor = r"""
        Lorem ipsum dolor sit amet, consectetur adipiscing elit. In nec metus bibendum, semper elit a, maximus quam. Phasellus consequat enim in sem convallis faucibus. Mauris sit amet nibh eget arcu tristique lobortis quis vel sem. Mauris fermentum nibh et dolor tempus, sit amet vulputate magna fringilla. Fusce eu eros gravida, mattis nisl ut, convallis arcu. Sed in arcu eu nisl maximus malesuada. Morbi in felis nunc. Donec purus tellus, commodo feugiat turpis a, congue tempor ipsum. Etiam vitae erat eu felis aliquam blandit. Maecenas odio metus, pellentesque et commodo eu, aliquet non turpis. Mauris vehicula eros vitae odio pulvinar iaculis. Phasellus commodo a felis quis accumsan.
        Phasellus varius viverra efficitur. Ut ullamcorper dui rhoncus elit consectetur, eu efficitur ligula sagittis. Phasellus sapien nisi, mollis ac velit a, consequat porttitor neque. Nullam bibendum, diam nec ullamcorper aliquam, neque dui congue tellus, vitae eleifend nisl dui vitae justo. Suspendisse odio felis, mattis non orci ac, imperdiet fermentum augue. Duis odio ligula, pulvinar quis tellus sed, volutpat consectetur erat. Donec vitae interdum velit. Nulla non elit nunc. Integer eget elementum magna. Aenean at ultrices mi. Maecenas id turpis tortor. Vivamus eu ipsum elit. Morbi sit amet consequat augue, eu iaculis orci.
        In eget pharetra ipsum, at mollis felis. Curabitur et dictum ipsum. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia curae; Sed sollicitudin commodo nisl id finibus. Suspendisse euismod ullamcorper ante, in aliquam ex rhoncus sodales. Vivamus varius lacus gravida urna interdum, ut imperdiet ex ultrices. In accumsan, magna nec tempus accumsan, nisi augue posuere sapien, ac tincidunt diam eros in neque. Vivamus ac cursus dolor, non luctus felis. In interdum eros luctus nisl fringilla luctus. Nullam vulputate hendrerit magna, sit amet efficitur nibh rhoncus et. Phasellus at lorem laoreet, finibus libero ut, luctus quam. Proin dapibus, velit pretium lacinia molestie, risus odio ornare leo, condimentum tristique arcu lectus faucibus lacus. Quisque mattis justo sit amet dui lacinia, in mollis sem viverra. Morbi quis tristique tellus. Phasellus vel elementum libero. Aenean a facilisis felis.
        Duis faucibus arcu vel justo suscipit dictum. Proin at nisi ornare, iaculis velit non, vehicula neque. Nullam mollis, sapien id maximus pharetra, orci nulla eleifend nisl, laoreet luctus mi ligula vel odio. Sed eros lacus, dignissim et magna commodo, molestie vulputate nunc. Proin vel leo vitae ipsum ultricies porta. Nullam mattis imperdiet neque et lacinia. Curabitur pulvinar arcu sit amet tellus accumsan sodales. In convallis, nunc porta accumsan consectetur, lectus nisi scelerisque lectus, non bibendum eros nisl vitae libero. Curabitur dictum tempus erat, non venenatis nibh vulputate eu. Fusce aliquam odio metus, nec fringilla ipsum ornare vitae. Sed at eros ac lacus ullamcorper venenatis ac id nulla. Aliquam facilisis sem sed massa feugiat, id suscipit lacus maximus.
        Morbi ac porttitor magna. Pellentesque habitant morbi tristique senectus et netus et malesuada fames ac turpis egestas. Mauris sagittis ipsum tellus. Morbi in urna hendrerit, interdum ligula a, suscipit dolor. Maecenas aliquam hendrerit velit, in efficitur nisi suscipit eget. Donec venenatis dapibus rhoncus. Morbi et blandit urna. Duis.
    """
    message = " Hey world ! ! _ ! !"
    message67 = r"""
.----..-..-.  .-.    .----..----..-. .-..----..-. .-.
{ {__  | | \ \/ /    { {__  | {_  | | | || {_  |  `| |
.-._} }| | / /\ \    .-._} }| {__ \ \_/ /| {__ | |\  |
`----' `-'`-'  `-'   `----' `----' `---' `----'`-' `-'
    """

    resp = stub.Echo(echo_pb2.EchoRequest(message=message67))
    print(f"Reply:-> {resp.message}")

if __name__=="__main__":
    main()