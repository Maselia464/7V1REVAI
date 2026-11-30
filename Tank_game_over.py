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
from pyexpat.errors import messages



quantity_number_0 = 0
quantity_number_1 = 1
quantity_number_2 = 2
quantity_number_3 = 3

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
from unicodedata import category
#Dictionnaire pour le script
from AoE2ScenarioParser.objects.support.area import Area
Liste_joueur = {
    1: PlayerId.ONE,
    2: PlayerId.TWO,
    3: PlayerId.THREE,
    4: PlayerId.FOUR,
    5: PlayerId.FIVE,
    6: PlayerId.SIX,
    7:PlayerId.SEVEN,
    8:PlayerId.EIGHT
}
one_sec = 3
tank_quantity = 1
variable_200 = 200
def tank_kill_player(scenario, trigger_manager):
    coordinate = (50,42,61,54)
    tanks_list=[UnitInfo.BATTERING_RAM.ID,UnitInfo.CAPPED_RAM.ID,UnitInfo.SIEGE_RAM.ID,BuildingInfo.MULE_CART.ID]
    X1, Y1,X2,Y2 = coordinate
    tank_reached_destination = trigger_manager.add_trigger(
        name="Tank reached destination",
        enabled=True,
        looping=True,
    )
    tank_reset = trigger_manager.add_trigger(
        name="Tank reset timer",
        enabled=True,
        looping=True,
    )
    sfx_tank_deploy = trigger_manager.add_trigger(
        name="Tank SFX deploying the bomb",
        enabled=True,
        looping=True,
    )
    display_timer = trigger_manager.add_trigger(
        name="Display the time left",
        enabled=False,
        looping=False,
        short_description="Tank will deploy is bomb in: <Variable 200>",
        display_on_screen=True,
    )
    display_timer.new_condition.variable_value(
        variable=variable_200,
        quantity=1000,
        comparison=Comparison.EQUAL,
    )
    tank_reached_destination.new_condition.timer(
        timer=one_sec,
    )
    for unit in range(len(tanks_list)):
        tank_reached_destination.new_condition.objects_in_area(
            source_player=PlayerId.EIGHT,
            object_list=tanks_list[unit],
            quantity=tank_quantity,
            area_x1=X1,
            area_x2=X2,
            area_y1=Y1,
            area_y2=Y2,
        )
        tank_reset.new_condition.objects_in_area(
            source_player=PlayerId.EIGHT,
            object_list=tanks_list[unit],
            quantity=1,
            area_x1=X1,
            area_x2=X2,
            area_y1=Y1,
            area_y2=Y2,
            inverted=True,
        )
        if tanks_list[unit] is not BuildingInfo.MULE_CART.ID:
            tank_reached_destination.new_condition.or_()

    tank_reached_destination.new_effect.change_variable(
        variable=variable_200,
        quantity=1,
        operation=Operation.SUBTRACT
    )
    tank_reached_destination.new_effect.activate_trigger(
        trigger_id=display_timer.trigger_id,
    )
    tank_reset.new_effect.change_variable(
        variable=variable_200,
        quantity=7,
        operation=Operation.SET,
    )
    tank_reset.new_effect.deactivate_trigger(
        trigger_id=display_timer.trigger_id,
    )

    sfx_tank_deploy.new_condition.timer(
        timer=one_sec,
    )
    sfx_tank_deploy.new_condition.variable_value(
        variable=variable_200,
        quantity=6,
        comparison=Comparison.EQUAL,
        inverted=False,
    )
    for p in range (1,9):
        player = Liste_joueur[p]
        sfx_tank_deploy.new_effect.play_sound(
            sound_name="Bomb_being_deployed",
            global_sound=True,
            source_player=player,
        )
        sfx_tank_deploy.new_effect.play_sound(
            sound_name="announcer_deploying_bomb",
            global_sound=True,
            source_player=player,
        )
    bomb_deployed = trigger_manager.add_trigger(
        name="Bomb has been deployed you loose",
        enabled=True,
        looping=True,
    )
    bomb_deployed.new_condition.variable_value(
        variable=variable_200,
        quantity=0,
        comparison=Comparison.LESS_OR_EQUAL,
    )
    bomb_deployed.new_condition.timer(
        timer=10,
    )
    for p in range (1,9):
        player = Liste_joueur[p]
        bomb_deployed.new_effect.play_sound(
            sound_name="tank_deployed_its_bomb",
            global_sound=True,
            source_player=player,
        )
    bomb_deployed.new_effect.declare_victory(
        source_player=PlayerId.EIGHT,
    )


