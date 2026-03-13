# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\tunable_utils\tunable_model.py
# Compiled at: 2025-07-01 00:29:16
# Size of source mod 2**32: 2965 bytes
from sims4.tuning.tunable import TunableSingletonFactory, AutoFactoryInit, HasTunableSingletonFactory, TunableResourceKey, TunableReference, Tunable, TunableVariant, OptionalTunable
import services, sims4.log, sims4.resources
logger = sims4.log.Logger("Objects", default_owner="epanero")

class TunableModel(TunableSingletonFactory):

    class _ModelFromResource(AutoFactoryInit, HasTunableSingletonFactory):
        FACTORY_TUNABLES = {"model": (TunableResourceKey(description="\n                The model's resource.\n                ",
                    resource_types=(
                   sims4.resources.Types.MODEL,)))}

        def get_model(self):
            return self.model

    class _ModelFromDefinition(AutoFactoryInit, HasTunableSingletonFactory):
        FACTORY_TUNABLES = {'definition':TunableReference(description="\n                The model's definition. \n                ",
           manager=(services.definition_manager())), 
         'apply_definition':Tunable(description="\n                If set, the definition is also swapped. Otherwise, only the\n                model is swapped.\n                ",
           tunable_type=bool,
           default=False)}

        def get_model(self):
            if self.apply_definition:
                return self.definition
            return self.definition.get_model(index=0)

    @staticmethod
    def _factory(model):
        return model.get_model()

    FACTORY_TYPE = _factory

    def __init__(self, **kwargs):
        (super().__init__)(model=TunableVariant(description="\n                Define the model to use.\n                ",
                  from_resource=(TunableModel._ModelFromResource.TunableFactory()),
                  from_definition=(TunableModel._ModelFromDefinition.TunableFactory()),
                  default="from_resource"), **kwargs)


class TunableModelOrDefault(OptionalTunable):

    def __init__(self, **kwargs):
        (super().__init__)(disabled_name="set_to_default_model", 
         enabled_name="set_to_custom_model", 
         tunable=TunableModel(description="\n                Specify the model to use.\n                "), **kwargs)
