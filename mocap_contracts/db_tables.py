"""The DAO and migration of every table message.

Written by tools/harpia_gen.py (`make gen`); do not edit. Use
mocap_contracts.db."""

from harpia_generated.db.Proposal_6f58e7a42c7e309d9a387385a52e6199_dao import Proposal_dao
from harpia_generated.migrate.Proposal_6f58e7a42c7e309d9a387385a52e6199_migrate import migrate_Proposal
from harpia_generated.db.Request_6f58e7a42c7e309d9a387385a52e6199_dao import Request_dao
from harpia_generated.migrate.Request_6f58e7a42c7e309d9a387385a52e6199_migrate import migrate_Request
from harpia_generated.db.Review_6f58e7a42c7e309d9a387385a52e6199_dao import Review_dao
from harpia_generated.migrate.Review_6f58e7a42c7e309d9a387385a52e6199_migrate import migrate_Review

TABLES = {
    "Proposal": (Proposal_dao, migrate_Proposal),
    "Request": (Request_dao, migrate_Request),
    "Review": (Review_dao, migrate_Review),
}
