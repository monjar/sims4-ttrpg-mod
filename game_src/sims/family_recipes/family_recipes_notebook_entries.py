# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\sims\family_recipes\family_recipes_notebook_entries.py
# Compiled at: 2025-07-01 00:29:16
# Size of source mod 2**32: 4510 bytes
from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from typing import *
from notebook.notebook_entry import NotebookEntryRecipe, EntryData, SubListData
from sims4.localization import LocalizationHelperTuning, ConcatenationStyle
from sims.family_recipes.family_recipes_tuning import FamilyRecipesTuning
import services
from distributor.shared_messages import IconInfoData
from sims4.resources import Types

class NotebookEntryFamilyRecipe(NotebookEntryRecipe):

    def get_definition_notebook_data(self, ingredient_cache: "list"=[]) -> "Optional[EntryData]":
        recipe_definition = self.get_recipe_definition()
        if recipe_definition is None or self.final_product is None:
            return
        selected_sim = services.active_sim_info()
        family_recipes_tracker = selected_sim.sim_info.family_recipes_tracker
        if family_recipes_tracker is None:
            return
        existing_family_recipe = family_recipes_tracker.get_family_recipe_by_buff(self.entry_object_definition_id)
        if existing_family_recipe:
            row_display = []
            buff_manager = services.get_instance_manager(Types.BUFF)
            buff = buff_manager.get(existing_family_recipe.buff_id)
            definition_manager = services.definition_manager()
            extra_ingredient = definition_manager.get(existing_family_recipe.ingredient_id)
            recipe_name = FamilyRecipesTuning.FAMILY_RECIPE_DATA.family_recipe_text.family_recipe_name_text(existing_family_recipe.recipe_name)
            recipe_owner = FamilyRecipesTuning.FAMILY_RECIPE_NOTEBOOK_DATA.family_recipe_notebook_text.original_creator_notebook_text(existing_family_recipe.recipe_owner)
            row_display.append(SubListData(None, 0, 0, True, False, LocalizationHelperTuning.NAME_VALUE_PAIR_STRUCTURE(FamilyRecipesTuning.FAMILY_RECIPE_NOTEBOOK_DATA.family_recipe_notebook_text.base_recipe_notebook_text(), LocalizationHelperTuning.get_object_name(self.final_product)), None, None))
            row_display.append(SubListData(None, 0, 0, True, False, recipe_owner, None, None))
            row_display.append(SubListData(None, 0, 0, True, False, LocalizationHelperTuning.NAME_VALUE_PAIR_STRUCTURE(FamilyRecipesTuning.FAMILY_RECIPE_NOTEBOOK_DATA.family_recipe_notebook_text.buff_notebook_text(), buff.buff_type.buff_name()), None, None))
            row_display.append(SubListData(None, 0, 0, True, False, LocalizationHelperTuning.NAME_VALUE_PAIR_STRUCTURE(FamilyRecipesTuning.FAMILY_RECIPE_NOTEBOOK_DATA.family_recipe_notebook_text.extra_ingredient_notebook_text(), LocalizationHelperTuning.get_object_name(extra_ingredient)), None, None))
            return EntryData(recipe_name, None, IconInfoData(obj_def_id=(self.final_product.id)), self._get_entry_tooltip(self.final_product), row_display, self.entry_sublist_is_sortable)
