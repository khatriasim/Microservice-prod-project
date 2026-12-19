
import logging
import grpc

from app.core.database import SessionLocal
from app.models.property import Property

from property.v1 import property_pb2
from property.v1 import property_pb2_grpc


logger = logging.getLogger(__name__)


class PropertyService(
    property_pb2_grpc.PropertyServiceServicer
):

    def GetAgentPropertyCount(self, request, context):

        db = SessionLocal()

        try:
            total_properties = (
                db.query(Property).filter(Property.agent_user_id == request.agent_id)
                .count()
            )

            return property_pb2.GetAgentPropertyCountResponse(
                agent_id=request.agent_id,
                total_properties=total_properties
            )

        except Exception:
            logger.exception("Failed to get agent property count")

            context.abort(
                grpc.StatusCode.INTERNAL,
                "Failed to retrieve agent property count"
            )

        finally:
            db.close()
