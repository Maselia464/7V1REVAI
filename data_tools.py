from email.headerregistry import UniqueUnstructuredHeader
from gc import enable
from idlelib.rpc import objecttable
from pickle import FALSE
from uuid import UUID
from collections import defaultdict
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
from typing import Optional




#trigger_manager = scenario.trigger_manager
max_population= 400
LARGE_BUILDINGS = {
    BuildingInfo.DONJON.ID,  # 2×2
}
def calculate_square_bounds(center_x, center_y, size):
    """
    Calcule un carré centré autour des coordonnées données, basé sur une taille fournie.

    Args:
        center_x (float | int): Coordonnée X centrale
        center_y (float | int): Coordonnée Y centrale
        size (float | int): Moitié de la largeur/hauteur du carré

    Returns:
        tuple: (square_x_a, square_x_b, square_y_a, square_y_b)
    """
    square_x_a = center_x - size
    square_x_b = center_x + size
    square_y_a = center_y - size
    square_y_b = center_y + size
    return square_x_a, square_x_b, square_y_a, square_y_b


def get_unit_reference_id(scenario: AoE2DEScenario, unit_id: str) -> str:
    """
    Récupère l'attribut reference_id d'une unité via son unit_id.
    Lève une ValueError si l'unité n'existe pas ou si reference_id manquant.
    """
    um = scenario.unit_manager
    # On récupère TOUTES les unités
    all_units = um.get_all_units()
    # Filtre sur l'ID de l’unité
    matching = [u for u in all_units if getattr(u, "unit_id", None) == unit_id]

    if not matching:
        raise ValueError(f"Aucune unité trouvée avec unit_id = '{unit_id}'")

    unit = matching[0]
    ref = getattr(unit, "reference_id", None)
    if ref is None:
        raise ValueError(f"L'unité '{unit_id}' n’a pas d’attribut reference_id")

    return ref
def create_display_text_trigger(scenario, name, description_order, text, display=True):
    trigger = scenario.trigger_manager.add_trigger(
        name=name,
        enabled=False,
        looping=False,
    )

    trigger.new_condition.accumulate_attribute(
        source_player=PlayerId.EIGHT,
        attribute=Attribute.UNUSED_RESOURCE_359,
        quantity=1000,
        inverted=False,
    )

    trigger.short_description = text
    trigger.display_on_screen = display
    trigger.description_order = description_order

    # 📌 Récupérer et retourner son ID
    trigger_id = next(
        (i for i, t in enumerate(scenario.trigger_manager.triggers) if t.name == name),
        None
    )
    return trigger_id
"""def create_spawn_trigger(scenario,params):
    building_id = params[0]
    unit_id = params[1]
    x = params[2]
    y = params[3]
    timer_value = params[4]
    quantity = params[5]
    attribute = params[6]
    spawn_rate = params[7]
    base_name = params[8]

    trigger = scenario.trigger_manager.add_trigger(
        name=base_name,
        enabled=False,
        looping=True,
    )

    # Ajoute les conditions
    trigger.new_condition.timer(timer=timer_value)
    if attribute is not None:
        trigger.new_condition.accumulate_attribute(
            source_player=PlayerId.EIGHT,
            attribute=attribute,
            quantity=quantity,
            inverted=True
        )
    trigger.new_condition.accumulate_attribute(
        source_player=PlayerId.EIGHT,
        attribute=Attribute.CURRENT_POPULATION,
        inverted=True,
        quantity=max_population,
    )

    # Ajoute les effets
    if building_id is not None:
        for _ in range(spawn_rate):
            trigger.new_effect.create_garrisoned_object(
                source_player=PlayerId.EIGHT,
                object_list_unit_id=building_id,
                object_list_unit_id_2=unit_id,
                area_x1=x,
                area_y1=y,
                area_x2=x,
                area_y2=y
            )

        if attribute is not None:
            trigger.new_effect.modify_resource(
                source_player=PlayerId.EIGHT,
                tribute_list=attribute,
                quantity=spawn_rate,
                operation=Operation.ADD
            )

    else:
        trigger.new_effect.create_object(
            source_player=PlayerId.EIGHT,
            object_list_unit_id=unit_id,
            location_x=x,
            location_y=y,
        )

        if attribute is not None:
            trigger.new_effect.modify_resource(
                source_player=PlayerId.EIGHT,
                tribute_list=attribute,
                quantity=spawn_rate,
                operation=Operation.ADD
            )

    return trigger"""

def create_multi_spawn_trigger(scenario, cfg):
    trigger = scenario.trigger_manager.add_trigger(
        name=cfg.name, enabled=False, looping=True,
    )

    # conditions : une seule fois pour tout le trigger
    trigger.new_condition.timer(timer=cfg.timer)
    if cfg.attribute is not None:
        trigger.new_condition.accumulate_attribute(
            source_player=PlayerId.EIGHT,
            attribute=cfg.attribute,
            quantity=cfg.quantity,
            inverted=True,
        )
    trigger.new_condition.accumulate_attribute(
        source_player=PlayerId.EIGHT,
        attribute=Attribute.CURRENT_POPULATION,
        inverted=True,
        quantity=max_population,
    )

    # effets : on boucle sur CHAQUE position
    for (x, y) in cfg.positions:
        if cfg.building is not None:
            search_size = 1 if cfg.building in LARGE_BUILDINGS else 0
            x1, x2, y1, y2 = calculate_square_bounds(x, y, search_size)
            for _ in range(cfg.spawn_rate):
                trigger.new_effect.create_garrisoned_object(
                    source_player=PlayerId.EIGHT,
                    object_list_unit_id=cfg.building,
                    object_list_unit_id_2=cfg.unit,
                    area_x1=x1, area_y1=y1, area_x2=x2, area_y2=y2,
                )
        else:
            trigger.new_effect.create_object(
                source_player=PlayerId.EIGHT,
                object_list_unit_id=cfg.unit,
                location_x=x, location_y=y,
            )

    if cfg.attribute is not None:
        trigger.new_effect.modify_resource(
            source_player=PlayerId.EIGHT,
            tribute_list=cfg.attribute,
            quantity=cfg.spawn_rate,
            operation=Operation.ADD,
        )

    return trigger
def create_spawn_trigger(scenario, params):
    building_id = params[0]
    unit_id = params[1]
    x = params[2]
    y = params[3]
    timer_value = params[4]
    quantity = params[5]
    attribute = params[6]
    spawn_rate = params[7]
    base_name = params[8]

    trigger = scenario.trigger_manager.add_trigger(
        name=base_name,
        enabled=False,
        looping=True,
    )

    # Ajoute les conditions
    trigger.new_condition.timer(timer=timer_value)
    if attribute is not None:
        trigger.new_condition.accumulate_attribute(
            source_player=PlayerId.EIGHT,
            attribute=attribute,
            quantity=quantity,
            inverted=True
        )
    trigger.new_condition.accumulate_attribute(
        source_player=PlayerId.EIGHT,
        attribute=Attribute.CURRENT_POPULATION,
        inverted=True,
        quantity=max_population,
    )

    # Ajoute les effets
    if building_id is not None:
        # Les bâtiments 2×2 (ex: Donjon) nécessitent une zone de recherche élargie
        # pour que le jeu détecte correctement l'ancre du bâtiment.
        # size=0 → zone 1×1 (x,x / y,y) | size=1 → zone 3×3 centrée sur (x,y)
        search_size = 1 if building_id in LARGE_BUILDINGS else 0
        x1, x2, y1, y2 = calculate_square_bounds(x, y, search_size)

        for _ in range(spawn_rate):
            trigger.new_effect.create_garrisoned_object(
                source_player=PlayerId.EIGHT,
                object_list_unit_id=building_id,
                object_list_unit_id_2=unit_id,
                area_x1=x1,
                area_y1=y1,
                area_x2=x2,
                area_y2=y2
            )

        if attribute is not None:
            trigger.new_effect.modify_resource(
                source_player=PlayerId.EIGHT,
                tribute_list=attribute,
                quantity=spawn_rate,
                operation=Operation.ADD
            )

    else:
        trigger.new_effect.create_object(
            source_player=PlayerId.EIGHT,
            object_list_unit_id=unit_id,
            location_x=x,
            location_y=y,
        )

        if attribute is not None:
            trigger.new_effect.modify_resource(
                source_player=PlayerId.EIGHT,
                tribute_list=attribute,
                quantity=spawn_rate,
                operation=Operation.ADD
            )

    return trigger
def modify_attributes_trigger(scenario, name, player, units):
    trigger = scenario.trigger_manager.add_trigger(
        name=name,
        enabled=False,
        looping=False,
    )

    for unit_block in units:
        unit_id = unit_block["unit"]
        modifications = unit_block["modifications"]

        for mod in modifications:
            if len(mod) == 3:
                attr, value, operation = mod
                trigger.new_effect.modify_attribute(
                    source_player=player,
                    object_list_unit_id=unit_id,
                    object_attributes=attr,
                    operation=operation,
                    quantity=value,
                )
            elif len(mod) == 4:
                attr, value, operation, msg = mod
                trigger.new_effect.modify_attribute(
                    source_player=player,
                    object_list_unit_id=unit_id,
                    object_attributes=attr,
                    operation=operation,
                    quantity=value,
                    message=msg,
                )
            else:
                raise ValueError(f"❌ Mauvais format de modification : {mod}")

    return trigger


def create_complex_toggle_trigger(scenario,name, toggle_logic):
    trigger = scenario.trigger_manager.add_trigger(
        name=name,
        enabled=False,
        looping=False,
    )

    for logic_block in toggle_logic:
        if len(logic_block) < 2:
            raise ValueError("Each block must be [True/False, trigger_names...]")

        enable = logic_block[0]
        target_names = logic_block[1:]

        for target_name in target_names:
            target_id = next(
                (i for i, t in enumerate(scenario.trigger_manager.triggers) if t.name == target_name),
                None
            )

            if target_id is None:
                print(f"[WARN] Trigger '{target_name}' not found.")
                continue

            if enable:
                trigger.new_effect.activate_trigger(trigger_id=target_id)
            else:
                trigger.new_effect.deactivate_trigger(trigger_id=target_id)

    # ⬇️ Récupération de l’ID
    trigger_id = next(
        (i for i, t in enumerate(scenario.trigger_manager.triggers) if t.name == name),
        None
    )

    return trigger_id
def create_toggle_trigger_range(scenario, name, start_trigger_name, end_trigger_name, enable,
                                trigger_manager: Optional[TriggerManager] = None,):
    # Trouver les IDs des triggers de début et de fin
    start_id = next((i for i, t in enumerate(scenario.trigger_manager.triggers) if t.name == start_trigger_name), None)
    end_id = next((i for i, t in enumerate(scenario.trigger_manager.triggers) if t.name == end_trigger_name), None)

    if start_id is None or end_id is None:
        raise ValueError("Start or end trigger name not found.")

    # Assurer l'ordre (au cas où)
    if start_id > end_id:
        start_id, end_id = end_id, start_id

    # Créer le trigger
    if trigger_manager is None:
        if scenario is None:
            raise ValueError("scenario ou trigger_manager doit être fourni")
        trigger_manager = scenario.trigger_manager
        if isinstance(name, int):
            trigger = trigger_manager.get_trigger(name)
        else:
            trigger = trigger_manager.add_trigger(
                name=name,
                enabled=False,
                looping=False,
            )

    for i in range(start_id, end_id + 1):
        target_trigger = scenario.trigger_manager.triggers[i]
        if enable == True:
            trigger.new_effect.activate_trigger(trigger_id=i)
        else:
            trigger.new_effect.deactivate_trigger(trigger_id=i)

    # Retourner l’ID du trigger créé
    trigger_id = next((i for i, t in enumerate(scenario.trigger_manager.triggers) if t.name == name), None)
    return trigger_id
def get_blacksmith_zone(scenario, taille=2):
    BLACKSMITH_ID = 103  # ID de la forge dans AoE2 DE
    TARGET_PLAYER = 8    # Joueur 8

    blacksmith_zone = None

    for units in scenario.unit_manager.units:
        for u in units:
            if isinstance(u, UUID):
                continue
            if u.unit_const == BLACKSMITH_ID and u.player == TARGET_PLAYER:
                # Trouvé une forge du joueur 8
                x, y = int(u.x), int(u.y)

                blacksmith_zone = {
                    "blacksmith_X_A": x - taille,
                    "blacksmith_Y_A": y - taille,
                    "blacksmith_X_B": x + taille,
                    "blacksmith_Y_B": y + taille
                }
                break  # On sort dès qu'on trouve une forge
        if blacksmith_zone:
            break

    return blacksmith_zone


def create_corner_flags(
        scenario,
        name,
        x1: int,
        y1: int,
        x2: int,
        y2: int,
        flag_unit_id: int,
        source_player: PlayerId = PlayerId.EIGHT,
        enabled: bool = False,
        looping: bool = False,
) -> tuple:
    """
    Place 4 drapeaux aux 4 coins d'un carré défini par (x1,y1) -> (x2,y2).

    Args:
        scenario         : Le scénario AoE2DE
        name (str | int) : Nom du trigger à créer (str), OU id d'un trigger existant (int).
                           Si int : le trigger existant est récupéré, enabled/looping sont ignorés.
        x1, y1           : Coin haut-gauche du carré
        x2, y2           : Coin bas-droit du carré
        flag_unit_id     : ID de l'objet à placer aux coins (ex: OtherInfo.FLAG_A.ID)
        source_player    : Joueur propriétaire des drapeaux (défaut: PlayerId.EIGHT)
        enabled (bool)   : Trigger activé au départ — ignoré si name est un int
        looping (bool)   : Trigger en boucle — ignoré si name est un int

    Returns:
        tuple: (trigger, trigger_id)
    """
    corners = [
        (x1, y1),  # Coin haut-gauche
        (x2, y1),  # Coin haut-droit
        (x1, y2),  # Coin bas-gauche
        (x2, y2),  # Coin bas-droit
    ]

    if isinstance(name, int):
        trigger = scenario.trigger_manager.get_trigger(name)
        trigger_id = name
    else:
        trigger = scenario.trigger_manager.add_trigger(
            name=name,
            enabled=enabled,
            looping=looping,
        )
        trigger_id = trigger.trigger_id

    for (cx, cy) in corners:
        trigger.new_effect.create_object(
            source_player=source_player,
            object_list_unit_id=flag_unit_id,
            location_x=cx,
            location_y=cy,
        )

    return trigger, trigger_id
VALID_DIPLOMACY = {
    "cAuraDiplomacyAll",
    "cAuraDiplomacyYou",
    "cAuraDiplomacyNeutralEnemy",
    "cAuraDiplomacyGaia",
    "cAuraDiplomacyGaiaYouAlly",
    "cAuraDiplomacyGaiaNeutralAlly",
    "cAuraDiplomacyAllButYou",
}

def outpost_aura_slow_function(name: str, aura_calls: list[dict]) -> str:
    """
    Génère une fonction XS avec un nom unique et autant de lignes xsAddAura que nécessaire.

    Paramètres :
        - name       : nom de la fonction XS (doit être unique dans le script)
        - aura_calls : liste de dicts contenant les arguments de chaque xsAddAura

    Chaque dict dans aura_calls doit contenir :
        - building   : ex. BuildingInfo.ARMY_TENT_C.ID
        - unit       : ex. UnitInfo.KING.ID
        - player     : ex. PlayerId.EIGHT
        - attribute  : ex. ObjectAttribute.MOVEMENT_SPEED
        - val1       : ex. 2
        - val2       : ex. 30.0
        - effects    : ex. permaAuraEffects
        - diplomacy  : une des valeurs de VALID_DIPLOMACY
    """

    for i, call in enumerate(aura_calls):
        if call['diplomacy'] not in VALID_DIPLOMACY:
            raise ValueError(
                f"[aura_call #{i + 1}] diplomacy invalide : '{call['diplomacy']}'\n"
                f"Valeurs acceptées : {sorted(VALID_DIPLOMACY)}"
            )

    aura_lines = ""
    for i, call in enumerate(aura_calls):
        aura_lines += f"""    bool aura{i + 1}Added = xsAddAura(
        {call['building']},
        {call['unit']},
        {call['player']},
        {call['attribute']},
        {call['val1']}, {call['val2']},
        {call['effects']},
        {call['diplomacy']}
    );
"""

    script = f"""
void {name}() {{
    int outpost_aura_effect = cAuraEffectBitMultiply + cAuraEffectBitRangeIndicator;
{aura_lines}}}
"""
    return script
BUILDINGS_TO_REMOVE = [
    BuildingInfo.WATCH_TOWER.ID,
    BuildingInfo.GUARD_TOWER.ID,
    BuildingInfo.KEEP.ID,
    BuildingInfo.BOMBARD_TOWER.ID,
    BuildingInfo.HARBOR.ID,
    BuildingInfo.ARMY_TENT_A.ID,
    BuildingInfo.ARMY_TENT_B.ID,
    BuildingInfo.ARMY_TENT_C.ID,
    BuildingInfo.ARMY_TENT_D.ID,
    BuildingInfo.ARMY_TENT_E.ID,
]

def clean_area_function(trigger, source_player, x1, y1, x2, y2, buildings=None):
    """
    Supprime les bâtiments dans la zone donnée.

    Paramètres :
        - trigger       : objet trigger existant
        - source_player : le joueur propriétaire des bâtiments à supprimer
        - x1, y1        : coin supérieur gauche du rectangle
        - x2, y2        : coin inférieur droit du rectangle
        - buildings     : liste de bâtiments spécifiques (optionnel)
                          Si None, utilise BUILDINGS_TO_REMOVE en entier
    """
    target_buildings = buildings if buildings is not None else BUILDINGS_TO_REMOVE

    for building_id in target_buildings:
        trigger.new_effect.remove_object(
            source_player=source_player,
            object_list_unit_id=building_id,
            area_x1=x1,
            area_y1=y1,
            area_x2=x2,
            area_y2=y2,
            object_state=ObjectState.ALIVE,
        )

def xs_chat_wave_composition(wave_compo, delay, name):
    '''
    :param wave_compo:
    :param delay:
    :return:
    '''
    if not isinstance(wave_compo,list):
        raise "You must use a list for this function"
    elif not isinstance(name,str):
        raise "You must use a txt for the name of the wave compo"
    elif not isinstance(delay,int):
        raise "delay settings must be an int"
    else:
        print("All variable are good to go")
    xs_compo_message =f"""int ctext_{name} = 0;
    rule {name}
    minInterval {delay}
    maxInterval {delay}
    active
    {{
    """
    f = 0
    for i, chat in enumerate(wave_compo):
        if f == 0:
            xs_compo_message +=f"""
            \n
            if (ctext_{name} == {i}){{
            xsSendChat("{chat}", -1);
            }}
            """
            f = 1
        else:
            xs_compo_message += f"""
            \n
            else if (ctext_{name} == {i}){{
            xsSendChat("{chat}", -1);
            }}
            """
    xs_compo_message += f"""
        else {{
        xsDisableSelf();
        return;
        }}
        ctext_{name} = ctext_{name} + 1;
        }}
        """
    return xs_compo_message

def move_trigger(trigger_manager,trigger_to_move,where_to_move):
    if not (isinstance(trigger_to_move, list) or isinstance(trigger_to_move, str)):
        raise "The trigger you are suppose to move must either is name or a list"
    elif not  isinstance(where_to_move,str):
        raise "The reference trigger must is name ingame only in a str format"
    else:
        print("Moving trigger ready")

    if isinstance(trigger_to_move,list):
        for move in range(len(trigger_to_move)):
            trigger_id_1 = next((i for i, trigger in enumerate(trigger_manager.triggers)
                                 if trigger.name == trigger_to_move[move]), None)
            trigger_id_2 = next((i for i, trigger in enumerate(trigger_manager.triggers)
                                 if trigger.name == where_to_move), None)
            trigger_manager.move_triggers([trigger_id_1], trigger_id_2)
    else:
        trigger_id_1 = next((i for i, trigger in enumerate(trigger_manager.triggers)
                             if trigger.name == trigger_to_move), None)
        trigger_id_2 = next((i for i, trigger in enumerate(trigger_manager.triggers)
                             if trigger.name == where_to_move), None)
        trigger_manager.move_triggers([trigger_id_1], trigger_id_2)
    return None
def get_triggers_by_names(trigger_manager, names):
    """Retourne {nom: trigger}. Lève une erreur si doublon ou nom manquant."""
    by_name = {}
    for t in trigger_manager.triggers:
        if t.name in by_name:
            raise ValueError(f"Doublon détecté dans les triggers : '{t.name}'")
        by_name[t.name] = t

    triggers = {}
    for name in names:
        if name not in by_name:
            raise KeyError(f"Trigger introuvable : '{name}'")
        triggers[name] = by_name[name]
    return triggers

def add_condition_to_triggers(scenario, condition_builder, *,
                              start_trigger_name=None, end_trigger_name=None,
                              names=None):
    """
    Applique une condition soit à une plage (start/end), soit à une liste de noms.
    """
    triggers = scenario.trigger_manager.triggers

    if names is not None:
        wanted = set(names)
        # Détection de doublons parmi les triggers ciblés
        seen = [t.name for t in triggers if t.name in wanted]
        dupes = {n for n in seen if seen.count(n) > 1}
        if dupes:
            raise ValueError(f"Doublon(s) détecté(s) : {dupes}")
        missing = wanted - set(seen)
        if missing:
            raise KeyError(f"Trigger(s) introuvable(s) : {missing}")
        targets = [t for t in triggers if t.name in wanted]

    elif start_trigger_name is not None and end_trigger_name is not None:
        start_id = next((i for i, t in enumerate(triggers) if t.name == start_trigger_name), None)
        end_id = next((i for i, t in enumerate(triggers) if t.name == end_trigger_name), None)
        if start_id is None or end_id is None:
            raise ValueError("Start or end trigger name not found.")
        if start_id > end_id:
            start_id, end_id = end_id, start_id
        targets = triggers[start_id:end_id + 1]

    else:
        raise ValueError("Fournis soit 'names', soit 'start_trigger_name' et 'end_trigger_name'.")

    affected = []
    for target in targets:
        condition_builder(target)
        affected.append(target.name)
    return affected
# ÇA → tu l'écris une fois, jamais retouché
def add_condition_to_trigger_range(scenario, start_trigger_name, end_trigger_name,
                                   condition_builder):
    triggers = scenario.trigger_manager.triggers
    start_id = next((i for i, t in enumerate(triggers) if t.name == start_trigger_name), None)
    end_id = next((i for i, t in enumerate(triggers) if t.name == end_trigger_name), None)
    if start_id is None or end_id is None:
        raise ValueError("Start or end trigger name not found.")
    if start_id > end_id:
        start_id, end_id = end_id, start_id
    affected = []
    for position, i in enumerate(range(start_id, end_id + 1)):
        target = triggers[i]
        condition_builder(target, position)
        affected.append(target.name)
    return affected

def spawn_range(wave, start, end):
    names = [s.name for s in wave]
    i = names.index(start)
    j = names.index(end)
    return wave[i:j+1]

TOWER_NAMES = {
    BuildingInfo.WATCH_TOWER.ID: "Watch Towers",
    BuildingInfo.GUARD_TOWER.ID: "Guard Towers",
    BuildingInfo.FIRE_TOWER.ID: "Fire Towers"
}

def get_tower_name(tower_type):
    return TOWER_NAMES.get(tower_type, "Towers")


def prepare_the_wave(scenario,trigger_manager, name, towers, start_name, end_name,trigger_for_activation):

    new_wave = trigger_manager.add_trigger(
        name=name,
        enabled=False,
        looping=False,
        execute_on_load=True,
    )
    trigger_for_activation.new_effect.activate_trigger(
        trigger_id=new_wave.trigger_id,
    )
    create_toggle_trigger_range(
        start_trigger_name=start_name,
        end_trigger_name=end_name,
        scenario=scenario,
        enable=False,
        name=new_wave.trigger_id,
    )

    fix_tp = trigger_manager.add_trigger(
        name=f"fix_tp {name}",
        enabled=False,
        looping=True,
        execute_on_load=False,
    )

    # 1) Regrouper les flags AVEC bonus par type de tour
    by_type = defaultdict(list)
    for flag_name, (x, y, tower_type, bonus) in towers.items():
        if bonus is not None:
            by_type[tower_type].append((flag_name, x, y, bonus))

    # 2) Un seul objectif d'affichage PAR TYPE de tour bonus
    for tower_type, entries in by_type.items():
        tower_name = get_tower_name(tower_type)
        display_trigger = trigger_manager.add_trigger(
            name=f"tower obj {name} {tower_name}",
            enabled=False,
            looping=True,
            execute_on_load=False,
            display_on_screen=True,
            short_description=f"- Destroy all {tower_name} in the area",
            description_order=80,
        )
        # une condition par flag de ce type (ET logique : toutes doivent tomber)
        for flag_name, x, y, bonus in entries:
            display_trigger.new_condition.objects_in_area(
                source_player=PlayerId.EIGHT,
                object_list=tower_type,
                quantity=1,
                area_x1=x,
                area_x2=x,
                area_y1=y,
                area_y2=y,
                inverted=False,
            )

    # 3) Effets par flag : téléport de fix + tribute bonus
    for flag_name, (x, y, tower_type, bonus) in towers.items():
        fix_tp.new_effect.teleport_object(
            source_player=PlayerId.EIGHT,
            location_x=x + 1,
            location_y=y + 1,
            area_x1=x,
            area_x2=x,
            area_y1=y,
            area_y2=y,
            object_type=ObjectType.MILITARY,
        )

        if bonus is not None:
            tower_bonus = trigger_manager.add_trigger(
                name=f"tower bonus {name} {x} {y}",
                enabled=False,
                looping=True,
                execute_on_load=False,
            )
            tower_bonus.new_condition.objects_in_area(
                source_player=PlayerId.EIGHT,
                object_list=tower_type,
                quantity=1,
                area_x1=x,
                area_x2=x,
                area_y1=y,
                area_y2=y,
                inverted=False,
            )
            for p in range(1, 8):
                tower_bonus.new_effect.tribute(
                    source_player=PlayerId.GAIA,
                    target_player=p,
                    quantity=bonus,
                    tribute_list=Attribute.STONE_STORAGE,
                )
            return new_wave
