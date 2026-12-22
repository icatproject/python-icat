"""Test that the included XSD files are valid according XML Schema.
"""

import pytest
pytest.importorskip("lxml")
from lxml import etree
from conftest import gettestdata, _skip

xml_schema_url = "http://www.w3.org/2009/XMLSchema/XMLSchema.xsd"

try:
    xml_schema = etree.XMLSchema(etree.parse(xml_schema_url))
except Exception as exc:
    _skip("Could not download or parse XML Schema: %s" % str(exc))

icatdata_xsd_files = [
    "icatdata-4.3.xsd",
    "icatdata-4.4.xsd",
    "icatdata-4.7.xsd",
    "icatdata-4.10.xsd",
    "icatdata-5.0.xsd",
    "icatdata-6.2.xsd",
]
ingest_xsd_files = [
    "ingest-10.xsd",
    "ingest-11.xsd",
]

@pytest.mark.parametrize("xsd_file", icatdata_xsd_files)
def test_xsd_icatdata(xsd_file):
    xsd_path = gettestdata(xsd_file)
    with xsd_path.open("rb") as f:
        xsd = etree.parse(f)
        xml_schema.assertValid(xsd)

@pytest.mark.parametrize("xsd_file", ingest_xsd_files)
def test_xsd_ingest(xsd_file):
    xsd_path = gettestdata(xsd_file)
    with xsd_path.open("rb") as f:
        xsd = etree.parse(f)
        xml_schema.assertValid(xsd)
