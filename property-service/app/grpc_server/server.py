
import logging
import os
from concurrent import futures

import grpc

from app.grpc_server.property_service import PropertyService
from property.v1 import property_pb2_grpc


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def serve():
    # Create the gRPC server
    server = grpc.server(
        futures.ThreadPoolExecutor(max_workers=10)
    )

    # Register our PropertyService implementation
    property_pb2_grpc.add_PropertyServiceServicer_to_server(
        PropertyService(),
        server
    )

    # Read port from environment variable
    grpc_port = os.getenv("GRPC_PORT", "50052")

    # Start listening for incoming gRPC requests
    server.add_insecure_port(f"[::]:{grpc_port}")
    server.start()

    logger.info("Property gRPC server running on port %s", grpc_port)

    try:
        server.wait_for_termination()
    except KeyboardInterrupt:
        logger.info("Shutting down Property gRPC server")
        server.stop(grace=5).wait()


if __name__ == "__main__":
    serve()
