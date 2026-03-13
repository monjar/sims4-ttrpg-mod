# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Lib\email\errors.py
# Compiled at: 2024-09-27 01:59:05
# Size of source mod 2**32: 3642 bytes


class MessageError(Exception):
    return


class MessageParseError(MessageError):
    return


class HeaderParseError(MessageParseError):
    return


class BoundaryError(MessageParseError):
    return


class MultipartConversionError(MessageError, TypeError):
    return


class CharsetError(MessageError):
    return


class MessageDefect(ValueError):

    def __init__(self, line=None):
        if line is not None:
            super().__init__(line)
        self.line = line


class NoBoundaryInMultipartDefect(MessageDefect):
    return


class StartBoundaryNotFoundDefect(MessageDefect):
    return


class CloseBoundaryNotFoundDefect(MessageDefect):
    return


class FirstHeaderLineIsContinuationDefect(MessageDefect):
    return


class MisplacedEnvelopeHeaderDefect(MessageDefect):
    return


class MissingHeaderBodySeparatorDefect(MessageDefect):
    return


MalformedHeaderDefect = MissingHeaderBodySeparatorDefect

class MultipartInvariantViolationDefect(MessageDefect):
    return


class InvalidMultipartContentTransferEncodingDefect(MessageDefect):
    return


class UndecodableBytesDefect(MessageDefect):
    return


class InvalidBase64PaddingDefect(MessageDefect):
    return


class InvalidBase64CharactersDefect(MessageDefect):
    return


class HeaderDefect(MessageDefect):

    def __init__(self, *args, **kw):
        (super().__init__)(*args, **kw)


class InvalidHeaderDefect(HeaderDefect):
    return


class HeaderMissingRequiredValue(HeaderDefect):
    return


class NonPrintableDefect(HeaderDefect):

    def __init__(self, non_printables):
        super().__init__(non_printables)
        self.non_printables = non_printables

    def __str__(self):
        return "the following ASCII non-printables found in header: {}".format(self.non_printables)


class ObsoleteHeaderDefect(HeaderDefect):
    return


class NonASCIILocalPartDefect(HeaderDefect):
    return
