"""Security anti-pattern detectors package."""

from detectors.eval_detector import detect as detect_eval
from detectors.command_detector import detect as detect_command
from detectors.sql_detector import detect as detect_sql
from detectors.tls_detector import detect as detect_tls
from detectors.debug_detector import detect as detect_debug
from detectors.cert_validation_detector import detect as detect_cert

ALL_DETECTORS = [
    detect_eval,
    detect_command,
    detect_sql,
    detect_tls,
    detect_debug,
    detect_cert,
]
