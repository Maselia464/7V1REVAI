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

instruction_panel_main=0
instruction_panel_middle=1
instruction_panel_bottom=2
activate_sequence=True,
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
camera_speed=2
text_animation = {
    "Start_text": "<AQUA>Welcome to Sisterland Pine, a 7 vs 1 map created by Maselia\n欢迎来到姐妹之地松林，这是由Maselia制作的7对1地图",
    "Second_start_text": "<ORANGE>Before we begin, a word from our sponsor: Dummy Tutorial\n在开始之前，先听听我们的赞助商：Dummy教程的一句话",

    "Section_A_text": "<AQUA>Your goal is to destroy the Normans donjon on the other side of the map\n你的目标是摧毁地图另一侧的诺曼底主塔",

    "Section_B_text": "<AQUA>To achieve this, you must complete various objectives to unlock the next area and earn important rewards, such as aging up\n为了达到目标，你需要完成多个任务以解锁下一区域，并获得重要奖励，比如升级时代",
    "Section_B_text_2": "<RED>Secondary objectives allow you to earn bonuses that will help you win the scenario\n完成副任务可以获得奖励，帮助你赢得这场战役",

    "Stone_credit_text": "<GREEN>Stone is crucial, it lets you purchase upgrades in the fortress for your units and economy. Spend it wisely, as upgrades cannot be refunded\n石头非常重要，它可以让你在要塞中为你的单位和经济购买升级。请明智地使用，因为升级无法退款",

    "Eco_part": "<AQUA>Regarding the economy, you won’t have access to villagers. To gather resources, you must use relics\n关于经济，你无法使用村民。要获取资源，你必须使用圣物",
    "Eco_part_2": "<PURPLE>You can buy relics inside your monastery and upgrade their efficiency in the fortress\n你可以在修道院购买圣物，并在要塞中提升它们的效率",
    "Eco_part_3": "<RED>Your military buildings are indestructible and produce units faster\n你的军事建筑不会被摧毁，并且生产单位的速度更快",

    "Mission_timer": "<RED>Each mission must be completed before the timer runs out. If the timer reaches zero, you lose the mission\n每个任务必须在倒计时结束前完成。如果计时器归零，你将输掉任务",
    "Fire_tower": "<YELLOW>Ensure the enemy does not destroy the fire tower at the entrance of your base. Each time it is destroyed, enemy units grow stronger\n确保敌人不要摧毁你基地入口的火塔。每次火塔被摧毁，敌方单位都会变得更强",

    "End_tutorial": "<AQUA>Thank you for listening to Dummy Tutorial. You may now start the game. Your host will select a mission from three difficulty levels: intermediate, advanced, or expert\n感谢你收听Dummy教程。现在你可以开始游戏了。你的主持人将从三个难度等级中选择一个任务：中级、高级或专家级",
    "End_tutorial_cam": "Tutorial complete. Free camera movement enabled.\n教程完成，已启用自由镜头模式。"
}
flare_coordinate_X =[140,148,156,164,143,151,160]
flare_coordinate_Y= [2,2,2,2,11,11,10]
monk_x_coordinate=[203,197,197,203]
monk_y_coordinate=[45,45,51,51]
demo_ship_coord_x= [206,206,208,211,212,215]
demo_ship_coord_y=[40,41,43,43,39,43]
damage_stuff_x=[213,(201,209),(202,208)]
damage_stuff_y=[42,(43,48),(50,53)]
remove_stuff=[(186,38,219,72),(190,113,219,137)]
Timer_coordinate=[(211,130),(216,115),(212,115),(208,115),(208,113,218,117)]

damage_object_quantity= 750
list_building_selection=[BuildingInfo.BARRACKS.ID,BuildingInfo.ARCHERY_RANGE.ID,BuildingInfo.STABLE.ID,BuildingInfo.SIEGE_WORKSHOP.ID,BuildingInfo.WONDER.ID,BuildingInfo.FORTRESS.ID,
                                    BuildingInfo.BLACKSMITH.ID,BuildingInfo.UNIVERSITY.ID,BuildingInfo.CASTLE.ID]
Camera_location=[35,32,
                 158,201,
                 106,70,
                 155,6,
                 203,48,
                 209,123,
                 56,50,
                 107,11
                 ]
display_time_animation=[25,25,40,40,40,40,20]
normand_donjon_timer=25
objective_timer= normand_donjon_timer + display_time_animation[1]
fortress_time=objective_timer + display_time_animation[2]
relic_time = fortress_time + display_time_animation[3]
Timer_trigger= relic_time + display_time_animation [4]
Fire_tower_timer=Timer_trigger + display_time_animation[5]
end_tuto= Fire_tower_timer + display_time_animation[6]
flare_fortress_time= 10
relic_time_A= 10
relic_time_B =25
timer_A=10
timer_b=15
end_tuto_free_cam=10
timer_end=40
def begining_animation(scenario):
    scenario_uuid = scenario.uuid
    area = Area.from_uuid(scenario_uuid)
    trigger_manager = scenario.trigger_manager

    Start_animation_camera = trigger_manager.add_trigger(
        name="Begining animation 1 cam",
        enabled=True,
        looping=True,
    )
    for animation_count in range (0,3):
        texte = [
            (
                "<RED>Welcome to Sisterland Pine, a reverse 7vs1 map made by Maselia. Your goal is to build an army and destroy the stupid ugly tower on the other side of the map.",
                UnitInfo.KING.ID
            ),
            (
                "<BLUE>Use the fortress to make special upgrades for your army and defeat the enemy garrison.",
                BuildingInfo.FORTRESS.ID
            ),
            (
                "<GREEN>Villagers are on vacation. Use the relics to gain resources; you can upgrade the incoming resources in your fortress.",
                BuildingInfo.MONASTERY.ID
            ),
        ]
        message_txt, icon = texte[animation_count]
        timer_message = animation_count * 10 + 5
        display_timer = 45 + timer_message
        panel_pos = animation_count
        Start_animation = trigger_manager.add_trigger(
            name=f"Begining animation {animation_count}",
            enabled=True,
            looping=False,
        )
        Start_animation.new_condition.timer(
            timer=timer_message,
        )
        Start_animation.new_effect.display_instructions(
            message=message_txt,
            object_list_unit_id=icon,
            display_time=display_timer,
            instruction_panel_position=panel_pos,
            source_player=PlayerId.EIGHT,
        )

