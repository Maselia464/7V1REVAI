from email.header import Header
from email.headerregistry import UniqueUnstructuredHeader
from gc import enable
from idlelib.rpc import objecttable
from pickle import FALSE
from typing import ClassVar
from uuid import UUID

from AoE2ScenarioParser.datasets.effects import attributes
from AoE2ScenarioParser.objects.support import area
from packaging.markers import Operator

from logging import disable
from AoE2ScenarioParser.datasets.trigger_lists import *
from AoE2ScenarioParser.scenarios.aoe2_de_scenario import AoE2DEScenario

# Information of unit/building/hero and tech IDs
from AoE2ScenarioParser.datasets.projectiles import ProjectileInfo
from AoE2ScenarioParser.datasets.object_support import Civilization, StartingAge
from AoE2ScenarioParser.datasets.object_support import *
from AoE2ScenarioParser.datasets.other import OtherInfo
from AoE2ScenarioParser.datasets.units import UnitInfo
from AoE2ScenarioParser.datasets.heroes import HeroInfo
from AoE2ScenarioParser.datasets.buildings import BuildingInfo
from AoE2ScenarioParser.datasets.techs import TechInfo
# Information about player IDs
from AoE2ScenarioParser.datasets.players import PlayerId, PlayerColorId, ColorId
from AoE2ScenarioParser import scenarios
from AoE2ScenarioParser.scenarios.aoe2_de_scenario import AoE2DEScenario
# Information about terrain IDs
from AoE2ScenarioParser.datasets.terrains import TerrainId

from AoE2ScenarioParser.datasets.trigger_lists import \
    DiplomacyState, Operation, ButtonLocation, PanelLocation, \
    TimeUnit, VisibilityState, DifficultyLevel, TechnologyState, \
    Comparison, ObjectAttribute, Attribute, UnitAIAction, \
    AttackStance, ObjectType, ObjectClass, DamageClass, \
    HeroStatusFlag, Hotkey, BlastLevel, TerrainRestrictions, \
    ColorMood, ObjectState, SecondaryGameMode, ChargeType, \
    ChargeEvent, CombatAbility, FogVisibility, GarrisonType, \
    OcclusionMode, ProjectileHitMode, ProjectileVanishMode, \
    UnitTrait, ProjectileSmartMode, Age, ActionType, VictoryTimerType

from AoE2ScenarioParser.objects.data_objects.trigger import Trigger
from AoE2ScenarioParser.objects.data_objects.unit import Unit
from AoE2ScenarioParser.objects.support import area
from AoE2ScenarioParser.objects.managers.unit_manager import UnitManager
from AoE2ScenarioParser.objects.managers.trigger_manager import TriggerManager
from AoE2ScenarioParser.objects.managers.map_manager import MapManager
from AoE2ScenarioParser.objects.managers.player_manager import PlayerManager
from AoE2ScenarioParser.objects.managers.message_manager import MessageManager

from AoE2ScenarioParser.objects.support.area import Area
from AoE2ScenarioParser.scenarios.support.data_triggers import DataTriggers

from AoE2ScenarioParser.objects.managers.option_manager import OptionManager

from AoE2ScenarioParser.datasets.support.info_dataset_base import InfoDatasetBase
from AoE2ScenarioParser.scenarios.aoe2_de_scenario import AoE2DEScenario
from pyexpat.errors import messages




def audio_transcript(scenario, trigger_manager):
    scenario_uuid = scenario.uuid
    area = Area.from_uuid(scenario_uuid)
    list = [(TechInfo.BLANK_TECHNOLOGY_39.ID,"First call",
             "Play audio instructions to your teammate to teach then the map, after that they can mute the "
             "calls from blacksmith (you will not hear the call)",11),
            (TechInfo.BLANK_TECHNOLOGY_38.ID, "second call",
             "Play a short version of the audio instruction (you will not hear the call)", 12),
            (TechInfo.BLANK_TECHNOLOGY_37.ID, "mute call",
             "You basically asking me to shut up and never spoke to you anymore! You are mean but fair :(", 13),
            (TechInfo.BLANK_TECHNOLOGY_36.ID, "VIP call",
             "Explain the VIP function to your teammate", 14),
            ]
    Liste_joueur = {
        1: PlayerId.ONE,
        2: PlayerId.TWO,
        3: PlayerId.THREE,
        4: PlayerId.FOUR,
        5: PlayerId.FIVE,
        6: PlayerId.SIX,
        7: PlayerId.SEVEN,
        8: PlayerId.EIGHT
    }
    audio_define = trigger_manager.add_trigger(
        name="audio define",
        enabled=True,
        looping=False,
    )
    for audio_play in range(len(list)):
        tech, name , desc, button = list[audio_play]
        if tech == TechInfo.BLANK_TECHNOLOGY_37.ID:
            min = 2
            max = 8
        else :
            min = 1
            max = 2
        for p in range (min,max):
            player = Liste_joueur[p]
            audio_define.new_effect.change_technology_location(
                source_player=player,
                object_list_unit_id_2=BuildingInfo.BLACKSMITH.ID,
                technology=tech,
                button_location=button,
            )
            audio_define.new_effect.change_technology_name(
                source_player=player,
                technology = tech,
                message=name,
            )
            audio_define.new_effect.change_technology_description(
                source_player=player,
                technology=tech,
                message=desc,
            )
            audio_define.new_effect.change_technology_research_time(
                source_player=player,
                technology=tech,
                quantity=2,
            )
        if tech == TechInfo.BLANK_TECHNOLOGY_39.ID:
            audio_define.new_effect.enable_disable_technology(
                source_player=PlayerId.ONE,
                technology=tech,
                enabled=True,
            )
        else:
            audio_define.new_effect.enable_disable_technology(
                source_player=PlayerId.ONE,
                technology=tech,
                enabled=False,
            )
    first_call = trigger_manager.add_trigger(
        name="First_call",
        enabled=True,
        looping=False,
    )
    first_timer = trigger_manager.add_trigger(
        name="First timer",
        enabled=False,
        looping=False,
    )
    first_timer.new_condition.timer(
        timer=240,
    )
    first_timer.new_effect.enable_disable_technology(
        source_player=PlayerId.ONE,
        technology=TechInfo.BLANK_TECHNOLOGY_38.ID,
        enabled=True
    )

    first_call.new_effect.activate_trigger(
        trigger_id=first_timer.trigger_id
    )
    first_call.new_condition.research_technology(
        technology=TechInfo.BLANK_TECHNOLOGY_39.ID,
        source_player=PlayerId.ONE,
    )
    for p in range (2,8):
        player = Liste_joueur[p]
        first_call.new_effect.play_sound(
            sound_name="voiceline_intro",
            source_player=player,
        )
        first_call.new_effect.modify_resource(
            source_player=player,
            operation=Operation.SET,
            quantity=1,
            tribute_list=Attribute.UNUSED_RESOURCE_066,
        )
        for i in range (1,5):
            first_call.new_effect.send_chat(
                source_player=player,
                message="---An audio tutorial is currently in play for you :)---"
            )


    for p in range(2, 8):
        player = Liste_joueur[p]
        second_call = trigger_manager.add_trigger(
            name=f"second call {player}",
            enabled=True,
            looping=False,
        )
        second_call.new_condition.research_technology(
            technology=TechInfo.BLANK_TECHNOLOGY_38.ID,
            source_player=PlayerId.ONE,
        )
        second_call.new_condition.accumulate_attribute(
            source_player=player,
            quantity=1,
            attribute=Attribute.UNUSED_RESOURCE_066,
        )
        second_call.new_effect.play_sound(
            sound_name="Voiceline_short_explanation",
            source_player = player,
        )
        for i in range (1,5):
            second_call.new_effect.send_chat(
                source_player=player,
                message="---An audio tutorial is currently in play for you :)---"
            )
        mute_call = trigger_manager.add_trigger(
            name=f"mute calls {player}",
            enabled=True,
            looping=False,
        )
        mute_call.new_condition.research_technology(
            technology=TechInfo.BLANK_TECHNOLOGY_37.ID,
            source_player=PlayerId.ONE,
        )
        mute_call.new_effect.modify_resource(
            source_player=player,
            operation=Operation.SET,
            quantity=0,
            tribute_list=Attribute.UNUSED_RESOURCE_066,
        )
    for p in range(2, 8):
        player = Liste_joueur[p]
        king_call = trigger_manager.add_trigger(
            name=f"King call {player}",
            enabled=False,
            looping=False,
        )
        king_call.new_condition.research_technology(
            technology=TechInfo.BLANK_TECHNOLOGY_36.ID,
            source_player=PlayerId.ONE,
        )
        king_call.new_condition.accumulate_attribute(
            source_player=player,
            quantity=1,
            attribute=Attribute.UNUSED_RESOURCE_066,
        )
        for i in range (1,5):
            king_call.new_effect.send_chat(
                source_player=player,
                message="---An audio tutorial is currently in play for you :)---"
            )
        king_call.new_effect.play_sound(
            sound_name="king_explanation",
            source_player=player,
        )


