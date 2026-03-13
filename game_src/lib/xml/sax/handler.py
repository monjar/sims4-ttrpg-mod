# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Lib\xml\sax\handler.py
# Compiled at: 2024-09-27 01:59:05
# Size of source mod 2**32: 14349 bytes
version = "2.0beta"

class ErrorHandler:

    def error(self, exception):
        raise exception

    def fatalError(self, exception):
        raise exception

    def warning(self, exception):
        print(exception)


class ContentHandler:

    def __init__(self):
        self._locator = None

    def setDocumentLocator(self, locator):
        self._locator = locator

    def startDocument(self):
        return

    def endDocument(self):
        return

    def startPrefixMapping(self, prefix, uri):
        return

    def endPrefixMapping(self, prefix):
        return

    def startElement(self, name, attrs):
        return

    def endElement(self, name):
        return

    def startElementNS(self, name, qname, attrs):
        return

    def endElementNS(self, name, qname):
        return

    def characters(self, content):
        return

    def ignorableWhitespace(self, whitespace):
        return

    def processingInstruction(self, target, data):
        return

    def skippedEntity(self, name):
        return


class DTDHandler:

    def notationDecl(self, name, publicId, systemId):
        return

    def unparsedEntityDecl(self, name, publicId, systemId, ndata):
        return


class EntityResolver:

    def resolveEntity(self, publicId, systemId):
        return systemId


feature_namespaces = "http://xml.org/sax/features/namespaces"
feature_namespace_prefixes = "http://xml.org/sax/features/namespace-prefixes"
feature_string_interning = "http://xml.org/sax/features/string-interning"
feature_validation = "http://xml.org/sax/features/validation"
feature_external_ges = "http://xml.org/sax/features/external-general-entities"
feature_external_pes = "http://xml.org/sax/features/external-parameter-entities"
all_features = [
 feature_namespaces, 
 feature_namespace_prefixes, 
 feature_string_interning, 
 feature_validation, 
 feature_external_ges, 
 feature_external_pes]
property_lexical_handler = "http://xml.org/sax/properties/lexical-handler"
property_declaration_handler = "http://xml.org/sax/properties/declaration-handler"
property_dom_node = "http://xml.org/sax/properties/dom-node"
property_xml_string = "http://xml.org/sax/properties/xml-string"
property_encoding = "http://www.python.org/sax/properties/encoding"
property_interning_dict = "http://www.python.org/sax/properties/interning-dict"
all_properties = [
 property_lexical_handler, 
 property_dom_node, 
 property_declaration_handler, 
 property_xml_string, 
 property_encoding, 
 property_interning_dict]
