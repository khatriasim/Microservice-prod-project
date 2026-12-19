import grpc

from property.v1 import property_pb2, property_pb2_grpc


class PropertyGrpcClient:

    def __init__(self, target: str):

        # Create communication channel
        self.channel = grpc.insecure_channel(target)

        # Create client stub using that channel
        self.stub = property_pb2_grpc.PropertyServiceStub(
            self.channel
        )

    def get_agent_property_count(self, agent_id: int):

        # Prepare request
        request = property_pb2.GetAgentPropertyCountRequest(
            agent_id=agent_id
        )

        # Call fastapi's  method
        response = self.stub.GetAgentPropertyCount(
            request,
            timeout=3
        )

        return response

    def close(self):
        self.channel.close()

_client = None

def get_property_grpc_client():
    global _client

    if _client is None:
        from django.conf import settings

        _client = PropertyGrpcClient(
            settings.PROPERTY_GRPC_SERVER
        )

    return _client