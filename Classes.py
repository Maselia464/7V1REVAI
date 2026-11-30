from email.headerregistry import UniqueUnstructuredHeader
from gc import enable
from idlelib.rpc import objecttable
from pickle import FALSE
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
from unicodedata import category
#Dictionnaire pour le script
from AoE2ScenarioParser.objects.support.area import Area
from Upgrade_station_dictionnary import technologie_page_desc_icon, technology_cost_icon, special_case_3, special_case_7
from Upgrade_station_dictionnary import Techno_message
from Upgrade_station_dictionnary import Techno_xs
bruiser_building = BuildingInfo.TENT_A.ID
support_building = BuildingInfo.TENT_B.ID
classes = {
    1:[HeroInfo.ATAULF.ID,"Pick the archer queen class, Starting composition : 4 villagers, 3 bombs 7 archers\nSpecial effect: Every technology related to archer, "
                          "skirmisher and cavalry archer give an additional +1 attack to said units (unique units included)",
       "Archer queen class",BuildingInfo.TENT_A.ID,1,HeroInfo.ARCHER_OF_THE_EYES.ID],
    2:[HeroInfo.ALEXANDER.ID,"Pick the barbarian class Starting composition : 6 villagers, 8 bombs, 2 archers\n Special effect: Palissade wall build 50% faster, you have access to the barbarian hut and your university is replaced with"
                             "The Men's Stronghold, placing a barbarian hut will generate 3 barbarians every 30 seconds that will fight for you, you cannot control then only point then in the general direction of the enemy, brbarian hut disapear after a while"
                             ,"Barbarian class",bruiser_building,2,HeroInfo.ATAULF.ID],
    3:[HeroInfo.ALGIRDAS.ID,"Pick sergeant table class. Starting composition : 12 villagers, 2 bombs\n Special effect : Your trade your unique techs and all units inside your castle and instead create your own unique units, gain spare parts by killing other enemy units",
       "Serjeant table class",bruiser_building,3,HeroInfo.POPE_LEO_I.ID],


    4:[HeroInfo.ARISTIDES.ID,"Pick le chef 6 étoiles, Gustau cordon bleu class : Starting composition 8 villagers, 4 archers, 1 bomb\n Special effect : Your blacksmith and university are replace with the 6 étoiles kitchen and administration of food, open restaurant for your teamate and cook amazing dish to buff their units stats",
       "Pick le chef 6 étoiles, Gustau cordon bleu class", support_building, 1,HeroInfo.ARISTIDES.ID],
    5:[HeroInfo.ALARIC_THE_GOTH.ID,"Pick the druid class : Starting composition : 8 villagers, 5 sheeps, 2 hunting wolf Special effect: You will be able to plants trees and create animals, you will also be able to bless your allies with nature god power",
       "Pick the druid class", support_building, 2, HeroInfo.POPE_LEO_I.ID]
}

def class_editing(scenario,Trigger,unit,description,name,building,button,player,icon):
    trigger_manager = scenario.trigger_manager  # ← aussi nécessaire !
    area = Area.from_uuid(scenario.uuid)
    class_allow = trigger_manager.add_trigger(
        name=f"Opening class",
        enabled=True,
        looping=False,
        execute_on_load=True,
    )
    class_allow = Trigger
    class_allow.new_effect.enable_disable_object(
        source_player=player,
        object_list_unit_id=unit,
        enabled=True,
    )
    class_allow.new_effect.change_train_location(
        source_player=player,
        object_list_unit_id=unit,
        object_list_unit_id_2=building,
        button_location=button,
    )
    class_allow.new_effect.change_object_cost(
        source_player=player,
        object_list_unit_id=unit,
        resource_1=Attribute.UNUSED_RESOURCE_499,
        resource_1_quantity=1,
    )
    class_allow.new_effect.change_object_icon(
        source_player=player,
        object_list_unit_id=unit,
        object_list_unit_id_2=icon,

    )
    if isinstance(name,str) and isinstance(description,str):
        class_allow.new_effect.change_object_name(
            source_player=player,
            object_list_unit_id=unit,
            message=name,
        )
        class_allow.new_effect.change_object_description(
            source_player=player,
            object_list_unit_id=unit,
            message=description,
        )
    elif isinstance(name,int) and isinstance(description,int):
        class_allow.new_effect.change_object_name(
            source_player=player,
            object_list_unit_id=unit,
            string_id=name,
        )
        class_allow.new_effect.change_object_description(
            source_player=player,
            object_list_unit_id=unit,
            string_id=description,
        )
    else:
        raise ("Both description and name must be an str or an ID, this is janky I know but keep it clean")
    return None
def class_effect(scenario,unit,name,starting_composition_script,effect_script,activate_id,button,player,icon):
    trigger_manager = scenario.trigger_manager  # ← aussi nécessaire !
    area = Area.from_uuid(scenario.uuid)
    if not isinstance(starting_composition_script, str):
        raise ValueError("The starting composition script is not an STR")
    if not isinstance(effect_script, (str, type(None))):
        raise ValueError("The script effect must either be None or empty")
    if not isinstance(activate_id, (int, type(None))):
        raise ValueError("The id must be an int or empty")
    class_choice = trigger_manager.add_trigger(
        name=f"{name} for p{player}",
        enabled=True,
        looping=False,
        execute_on_load=True,
    )
    class_choice.new_condition.objects_in_area(
        source_player=player,
        object_list=unit,
        quantity=1,
        **area.select_entire_map().to_dict(),
    )

    class_choice.new_effect.remove_object(
        source_player=player,
        object_list_unit_id=unit,
        **area.select_entire_map().to_dict(),
    )
    return None

