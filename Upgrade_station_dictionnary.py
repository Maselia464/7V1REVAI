# Ceci est le dictionnaire de la station d'amélioration,
from email.headerregistry import UniqueUnstructuredHeader

from AoE2ScenarioParser.datasets.heroes import HeroInfo
from AoE2ScenarioParser.datasets.techs import TechInfo
from AoE2ScenarioParser.datasets.trigger_lists import Attribute, ObjectAttribute, Operation
from AoE2ScenarioParser.datasets.units import UnitInfo

# from pandas.core.common import not_none

food = 0
wood = 1
gold = 3
stone = 2
special_case = 2
special_case_2 = 3
special_case_3 = 4
special_case_4 = 5
special_case_5 = 6
special_case_6 = 7
special_case_7 = 8
special_case_8 = 9
special_case_9 = 10
special_case_10 = 11
special_case_11 = 12  # 5 units, same attribute, valeur_XS individuelle (siège + organ guns)
special_case_12 = 13  # extends 108 : siège range + bélier armure + organ guns range
special_case_13 = 14  # extends 107 : siège projectile + bélier HP + organ guns projectile
quantity_number_0 = 0
quantity_number_1 = 1
quantity_number_2 = 2
quantity_number_3 = 3

quantity_number_5000 = 5000
technologie_page_desc_icon = {
    # Ce dictionnaire est pour les tech qui font office d'ouverture de page, première élément les icônes; deuxièmes les descriptions
    1: [53, "Open the infantry upgrades and allow you to upgrade infantry units"],
    2: [45, "Open the cavalry upgrades and allow you to upgrade cavalry units"],
    3: [54, "Open the archery upgrades and allow you to upgrade ranged units"],
    4: [197, "Open the siege upgrades and allow you to upgrade siege units"],
    5: [210, "Open the economy upgrades and allow you to upgrade villagers and trade"],
    6: [4, "Go back to the technology category"],
}

technology_cost_icon = {
    # ID:[type coûts, Nombre de fois pour être dev, non attribuer, quantiter coûts 2, type coûts 3, quantiter resource 3, ICON]
    # --------------------------- Tech infantry
    1: [stone, 300, 3, None, Attribute.UNUSED_RESOURCE_010, 1, 44],
    2: [stone, 300, 3, None, Attribute.UNUSED_RESOURCE_018, 1, 124],
    3: [stone, 300, 3, None, Attribute.UNUSED_RESOURCE_124, 1, 176],
    4: [stone, 300, 3, None, Attribute.UNUSED_RESOURCE_030, 1, 22],
    5: [stone, 300, 3, None, Attribute.UNUSED_RESOURCE_031, 1, 114],
    6: [stone, 300, 3, None, Attribute.UNUSED_RESOURCE_051, 1, 107],
    7: [stone, 300, 3, None, Attribute.UNUSED_RESOURCE_059, 1, 67],
    8: [stone, 100, 5, None, Attribute.UNUSED_RESOURCE_060, 1, 91],
    # -------------------------------------------------------------- Tech cavalry
    9: [stone, 300, 3, None, Attribute.UNUSED_RESOURCE_123, 1, 45],
    10: [stone, 300, 3, None, Attribute.UNUSED_RESOURCE_061, 1, 23],
    11: [stone, 300, 3, None, Attribute.UNUSED_RESOURCE_066, 1, 110],
    12: [stone, 300, 3, None, Attribute.UNUSED_RESOURCE_120, 1, 106],
    13: [stone, 300, 3, None, Attribute.UNUSED_RESOURCE_121, 1, 114],
    14: [stone, 300, 3, None, Attribute.UNUSED_RESOURCE_122, 1, 10],
    15: [stone, 300, 3, None, Attribute.UNUSED_RESOURCE_72, 1, 19],
    16: [stone, 150, 5, None, Attribute.UNUSED_RESOURCE_73, 1, 91],
    # --------------------------------------------------------------- Tech Archery and GUN
    17: [stone, 300, 3, None, Attribute.UNUSED_RESOURCE_74, 1, 35],
    18: [stone, 300, 3, None, Attribute.UNUSED_RESOURCE_75, 1, 112],
    19: [stone, 300, 3, None, Attribute.UNUSED_RESOURCE_76, 1, 124],
    20: [stone, 300, 3, None, Attribute.UNUSED_RESOURCE_102, 1, 37],
    21: [stone, 300, 3, None, Attribute.UNUSED_RESOURCE_103, 1, 8],
    22: [stone, 300, 3, None, Attribute.UNUSED_RESOURCE_104, 1, 52],
    23: [stone, 150, 5, None, Attribute.UNUSED_RESOURCE_105, 1, 91],
    # --------------------------------------------------------------- # Siege
    24: [stone, 300, 3, None, Attribute.UNUSED_RESOURCE_106, 1, 18],
    25: [stone, 300, 3, None, Attribute.UNUSED_RESOURCE_107, 1, 126],
    26: [stone, 300, 3, None, Attribute.UNUSED_RESOURCE_108, 1, 220],
    27: [stone, 300, 3, None, Attribute.UNUSED_RESOURCE_109, 1, 107],
    28: [stone, 300, 3, None, Attribute.UNUSED_RESOURCE_110, 1, 25],
    29: [stone, 300, 3, None, Attribute.UNUSED_RESOURCE_111, 1, 86],
    30: [stone, 300, 3, None, Attribute.UNUSED_RESOURCE_112, 1, 100],
    31: [stone, 200, 4, None, Attribute.UNUSED_RESOURCE_113, 1, 60],
    # -------------------------- Eco / villagers
    32: [stone, 200, 5, None, Attribute.UNUSED_RESOURCE_114, 1, 3],  # GOLD PRODUCTION
    33: [stone, 200, 5, None, Attribute.UNUSED_RESOURCE_115, 1, 71],  # WOOD PRODUCTION
    34: [stone, 200, 5, None, Attribute.UNUSED_RESOURCE_116, 1, 171],  # FOOD PRODUCTION
    35: [stone, 400, 3, None, Attribute.UNUSED_RESOURCE_117, 1, 217],  # RELIC cost
    36: [stone, 450, 4, None, Attribute.UNUSED_RESOURCE_118, 1, 11],  # GARRISON CAPACITY
    37: [stone, 250, 5, None, Attribute.UNUSED_RESOURCE_119, 1, 212],  # POP BONUS
    # -------------------------- Production bonus via Task 156 (une par catégorie)
    38: [stone, 750, 3, None, Attribute.UNUSED_RESOURCE_125, 1, 154],  # INFANTRY PRODUCTION
    39: [stone, 900, 3, None, Attribute.UNUSED_RESOURCE_126, 1, 154],  # CAVALRY PRODUCTION
    40: [stone, 800, 3, None, Attribute.UNUSED_RESOURCE_127, 1, 154],  # ARCHERY PRODUCTION
    41: [stone, 950, 3, None, Attribute.UNUSED_RESOURCE_128, 1, 169], # SIEGE PRODUCTION
}

Techno_xs = {
    100: ("\nvoid Script_XS_{s}_{u}_{player}() {{\n"  # TRUE OR FALSE CASE\n
          "xsEffectAmount({operateur}, {unit_ID}, {attribute}, {valeur_XS}, {player});\n"
          "}}\n"
          ),
    101: ("\nvoid Script_XS_{s}_{u}_{player}() {{\n"  # SPECIAL_CASE\n
          "xsEffectAmount({operateur}, {unit_ID}, {attribute}, {valeur_XS}, {player});\n"
          "xsEffectAmount({operateur}, {unit_ID_2}, {attribute}, {valeur_XS_2}, {player});\n"
          "}}"
          ),
    102: ("\nvoid Script_XS_{s}_{u}_{player}() {{\n"  # SPECIAL CASE 2
          "xsEffectAmount({operateur}, {unit_ID}, {attribute}, {valeur_XS}, {player});\n"
          "xsEffectAmount({operateur}, {unit_ID_2}, {attribute}, {valeur_XS_2}, {player});\n"
          "xsEffectAmount({operateur}, {unit_ID_3}, {attribute}, {valeur_XS_3}, {player});\n"
          "}}\n"
          ),
    103: ("\nvoid Script_XS_{s}_{u}_{player}() {{\n"  # SPECIAL CASE 3
          "xsEffectAmount({operateur}, {unit_ID}, {attribute}, {valeur_XS}, {player});\n"
          "xsEffectAmount({operateur}, {unit_ID_2}, {attribute}, {valeur_XS_2}, {player});\n"
          "xsEffectAmount({operateur}, {unit_ID_3}, {attribute}, {valeur_XS_3}, {player});\n"

          "xsEffectAmount({operateur}, {unit_ID}, {attribute_2}, {valeur_XS}, {player});\n"
          "xsEffectAmount({operateur}, {unit_ID_2}, {attribute_2}, {valeur_XS_2}, {player});\n"
          "xsEffectAmount({operateur}, {unit_ID_3}, {attribute_2}, {valeur_XS_3}, {player});\n"
          "}}\n"),

    104: ("\nvoid Script_XS_{s}_{u}_{player}() {{\n"  # Special CASE 4
          "xsEffectAmount({operateur}, {unit_ID}, {attribute_2}, {valeur_XS}, {player});\n"
          "xsEffectAmount({operateur}, {unit_ID_2}, {attribute_2}, {valeur_XS}, {player});\n"

          "xsEffectAmount({operateur}, {unit_ID}, {attribute}, {valeur_XS}, {player});\n"
          "xsEffectAmount({operateur}, {unit_ID_2}, {attribute}, {valeur_XS}, {player});\n"
          "}}\n"
          ),
    105: ("\nvoid Script_XS_{s}_{u}_{player}() {{\n"  # Special CASE 4
          "xsEffectAmount({operateur}, {unit_ID}, {attribute}, {valeur_XS}, {player});\n"
          "xsEffectAmount({operateur_2}, {unit_ID_2}, {attribute_2}, {valeur_XS_2}, {player});\n"
          "}}\n"
          ),
    106: ("\nvoid Script_XS_{s}_{u}_{player}() {{\n"
          "xsEffectAmount({operateur}, {unit_ID}, {attribute}, {valeur_XS}, {player});\n"
          "xsEffectAmount({operateur}, {unit_ID}, {attribute_2}, {valeur_XS}, {player});\n"
          "xsEffectAmount({operateur}, {unit_ID}, {attribute_3}, {valeur_XS}, {player});\n"

          "}}\n"
          ),
    107: ("\nvoid Script_XS_{s}_{u}_{player}() {{\n"  # SPECIAL CASE 6
          "xsEffectAmount({operateur}, {unit_ID}, {attribute}, {valeur_XS}, {player});\n"
          "xsEffectAmount({operateur}, {unit_ID_2}, {attribute}, {valeur_XS_2}, {player});\n"
          "xsEffectAmount({operateur}, {unit_ID_3}, {attribute}, {valeur_XS_3}, {player});\n"

          "xsEffectAmount({operateur_2}, {unit_ID_4}, {attribute}, {valeur_XS_4}, {player});\n"
          "xsEffectAmount({operateur_2}, {unit_ID_5}, {attribute}, {valeur_XS_4}, {player});\n"
          "xsEffectAmount({operateur_2}, {unit_ID_6}, {attribute}, {valeur_XS_4}, {player});\n"

          "xsEffectAmount({operateur}, {unit_ID}, {attribute_2}, {valeur_XS}, {player});\n"
          "xsEffectAmount({operateur}, {unit_ID_2}, {attribute_2}, {valeur_XS_2}, {player});\n"
          "xsEffectAmount({operateur}, {unit_ID_3}, {attribute_2}, {valeur_XS_3}, {player});\n"

          "xsEffectAmount({operateur_2}, {unit_ID_4}, {attribute_2}, {valeur_XS_4}, {player});\n"
          "xsEffectAmount({operateur_2}, {unit_ID_5}, {attribute_2}, {valeur_XS_4}, {player});\n"
          "xsEffectAmount({operateur_2}, {unit_ID_6}, {attribute_2}, {valeur_XS_4}, {player});\n"

          "xsEffectAmount({operateur}, {unit_ID_4}, {attribute_3}, {valeur_XS_5}, {player});\n"
          "xsEffectAmount({operateur}, {unit_ID_5}, {attribute_3}, {valeur_XS_5}, {player});\n"
          "xsEffectAmount({operateur}, {unit_ID_6}, {attribute_3}, {valeur_XS_5}, {player});\n"
          "}}\n"),
    108: ("\nvoid Script_XS_{s}_{u}_{player}() {{\n"  # SPECIAL CASE 2
          "xsEffectAmount({operateur}, {unit_ID}, {attribute}, {valeur_XS}, {player});\n"
          "xsEffectAmount({operateur}, {unit_ID_2}, {attribute}, {valeur_XS}, {player});\n"
          "xsEffectAmount({operateur}, {unit_ID_3}, {attribute}, {valeur_XS}, {player});\n"

          "xsEffectAmount({operateur_2}, {unit_ID_4}, {attribute}, {valeur_XS_4}, {player});\n"
          "xsEffectAmount({operateur_2}, {unit_ID_5}, {attribute}, {valeur_XS_4}, {player});\n"
          "xsEffectAmount({operateur_2}, {unit_ID_6}, {attribute}, {valeur_XS_4}, {player});\n"

          "xsEffectAmount({operateur}, {unit_ID_4}, {attribute_2}, {valeur_XS_5}, {player});\n"
          "xsEffectAmount({operateur}, {unit_ID_5}, {attribute_2}, {valeur_XS_5}, {player});\n"
          "xsEffectAmount({operateur}, {unit_ID_6}, {attribute_2}, {valeur_XS_5}, {player});\n"
          "}}\n"),
    109: ("\nvoid Script_XS_{s}_{u}_{player}() {{\n"  # SPECIAL CASE 2
          "xsEffectAmount({operateur}, {unit_ID}, {attribute}, {valeur_XS}, {player});\n"
          "xsEffectAmount({operateur}, {unit_ID_2}, {attribute}, {valeur_XS_2}, {player});\n"
          "xsEffectAmount({operateur}, {unit_ID_3}, {attribute}, {valeur_XS_3}, {player});\n"
          "xsEffectAmount({operateur}, {unit_ID_4}, {attribute}, {valeur_XS_4}, {player});\n"
          "}}\n"

          ),
    110: ("\nvoid Script_XS_{s}_{u}_{player}() {{\n"  # SPECIAL CASE 9 - 4 unités + attribute_2
          "xsEffectAmount({operateur}, {unit_ID}, {attribute}, {valeur_XS}, {player});\n"
          "xsEffectAmount({operateur}, {unit_ID_2}, {attribute}, {valeur_XS_2}, {player});\n"
          "xsEffectAmount({operateur}, {unit_ID_3}, {attribute}, {valeur_XS_3}, {player});\n"
          "xsEffectAmount({operateur}, {unit_ID_4}, {attribute}, {valeur_XS_4}, {player});\n"

          "xsEffectAmount({operateur}, {unit_ID}, {attribute_2}, {valeur_XS}, {player});\n"
          "xsEffectAmount({operateur}, {unit_ID_2}, {attribute_2}, {valeur_XS_2}, {player});\n"
          "xsEffectAmount({operateur}, {unit_ID_3}, {attribute_2}, {valeur_XS_3}, {player});\n"
          "xsEffectAmount({operateur}, {unit_ID_4}, {attribute_2}, {valeur_XS_4}, {player});\n"
          "}}\n"
          ),
    # ------ Organ Gun templates ------
    111: ("\nvoid Script_XS_{s}_{u}_{player}() {{\n"  # SPECIAL CASE 11 - 5 unités (siège x3 + organ gun x2)
          "xsEffectAmount({operateur}, {unit_ID}, {attribute}, {valeur_XS}, {player});\n"
          "xsEffectAmount({operateur}, {unit_ID_2}, {attribute}, {valeur_XS_2}, {player});\n"
          "xsEffectAmount({operateur}, {unit_ID_3}, {attribute}, {valeur_XS_3}, {player});\n"
          "xsEffectAmount({operateur}, {unit_ID_4}, {attribute}, {valeur_XS_4}, {player});\n"
          "xsEffectAmount({operateur}, {unit_ID_5}, {attribute}, {valeur_XS_5}, {player});\n"
          "}}\n"
          ),
    112: ("\nvoid Script_XS_{s}_{u}_{player}() {{\n"  # SPECIAL CASE 12 - siège range + bélier armure + organ guns range
          "xsEffectAmount({operateur}, {unit_ID}, {attribute}, {valeur_XS}, {player});\n"
          "xsEffectAmount({operateur}, {unit_ID_2}, {attribute}, {valeur_XS}, {player});\n"
          "xsEffectAmount({operateur}, {unit_ID_3}, {attribute}, {valeur_XS}, {player});\n"

          "xsEffectAmount({operateur_2}, {unit_ID_4}, {attribute}, {valeur_XS_4}, {player});\n"
          "xsEffectAmount({operateur_2}, {unit_ID_5}, {attribute}, {valeur_XS_4}, {player});\n"
          "xsEffectAmount({operateur_2}, {unit_ID_6}, {attribute}, {valeur_XS_4}, {player});\n"

          "xsEffectAmount({operateur}, {unit_ID_4}, {attribute_2}, {valeur_XS_5}, {player});\n"
          "xsEffectAmount({operateur}, {unit_ID_5}, {attribute_2}, {valeur_XS_5}, {player});\n"
          "xsEffectAmount({operateur}, {unit_ID_6}, {attribute_2}, {valeur_XS_5}, {player});\n"

          "xsEffectAmount({operateur}, {unit_ID_7}, {attribute}, {valeur_XS}, {player});\n"
          "xsEffectAmount({operateur}, {unit_ID_8}, {attribute}, {valeur_XS}, {player});\n"
          "}}\n"
          ),
    113: ("\nvoid Script_XS_{s}_{u}_{player}() {{\n"  # SPECIAL CASE 13 - siège projectile + bélier HP + organ guns projectile
          "xsEffectAmount({operateur}, {unit_ID}, {attribute}, {valeur_XS}, {player});\n"
          "xsEffectAmount({operateur}, {unit_ID_2}, {attribute}, {valeur_XS_2}, {player});\n"
          "xsEffectAmount({operateur}, {unit_ID_3}, {attribute}, {valeur_XS_3}, {player});\n"

          "xsEffectAmount({operateur_2}, {unit_ID_4}, {attribute}, {valeur_XS_4}, {player});\n"
          "xsEffectAmount({operateur_2}, {unit_ID_5}, {attribute}, {valeur_XS_4}, {player});\n"
          "xsEffectAmount({operateur_2}, {unit_ID_6}, {attribute}, {valeur_XS_4}, {player});\n"

          "xsEffectAmount({operateur}, {unit_ID}, {attribute_2}, {valeur_XS}, {player});\n"
          "xsEffectAmount({operateur}, {unit_ID_2}, {attribute_2}, {valeur_XS_2}, {player});\n"
          "xsEffectAmount({operateur}, {unit_ID_3}, {attribute_2}, {valeur_XS_3}, {player});\n"

          "xsEffectAmount({operateur_2}, {unit_ID_4}, {attribute_2}, {valeur_XS_4}, {player});\n"
          "xsEffectAmount({operateur_2}, {unit_ID_5}, {attribute_2}, {valeur_XS_4}, {player});\n"
          "xsEffectAmount({operateur_2}, {unit_ID_6}, {attribute_2}, {valeur_XS_4}, {player});\n"

          "xsEffectAmount({operateur}, {unit_ID_4}, {attribute_3}, {valeur_XS_5}, {player});\n"
          "xsEffectAmount({operateur}, {unit_ID_5}, {attribute_3}, {valeur_XS_5}, {player});\n"
          "xsEffectAmount({operateur}, {unit_ID_6}, {attribute_3}, {valeur_XS_5}, {player});\n"

          "xsEffectAmount({operateur}, {unit_ID_7}, {attribute}, {valeur_XS}, {player});\n"
          "xsEffectAmount({operateur}, {unit_ID_8}, {attribute}, {valeur_XS}, {player});\n"
          "xsEffectAmount({operateur}, {unit_ID_7}, {attribute_2}, {valeur_XS}, {player});\n"
          "xsEffectAmount({operateur}, {unit_ID_8}, {attribute_2}, {valeur_XS}, {player});\n"
          "}}\n"
          ),
    # ["cAddAttribute",904,,,],
    # Amélioration infantrie
    1: ["cAddAttribute", 906, 9, "256*4 + 1", False],  # Infantrie attaque upgrade
    2: ["cAddAttribute", 906, 0, 10, False],  # Amélioration HP
    3: ["cMulAttribute", 906, 10, 0.95, False],  # Vitesse d'attaque
    4: ["cAddAttribute", 906, 8, "256*4 + 1", True, 906, "256*3 + 1"],  # Armure
    5: ["cAddAttribute", 906, 109, 10, False],  # Régénération des PV
    6: ["cAddAttribute", 906, 22, 0.10, False],  # Radius
    7: ["cMulAttribute", 906, 5, 1.05, False],  # Vitesse de déplacement
    8: ["cMulAttribute", 906, 101, 0.85, False],  # Temps d'entrainement
    # Amélioration cavalerie
    9: ["cAddAttribute", 912, 9, "256*4 + 2", True, 947, "256*4 + 2"],  # Attaque
    10: ["cAddAttribute", 912, 8, "256*4 + 3", special_case_8, 912, "256*3 + 3", 947, "256*3 + 3", 947, "256*4 + 3"],
    # Armure (duplicata renommé)
    11: ["cMulAttribute", 912, 0, 1.20, special_case_8, 947, 1.20, 239, 0.95, 558, 0.95],  # Point de vie
    12: ["cAddAttribute", 912, 12, 0.50, True, 947, 0.50],  # Portée maximale
    13: ["cAddAttribute", 912, 109, 30, True, 947, 30],  # Régénération PV
    14: ["cMulAttribute", 912, 5, 1.10, True, 947, 1.10],  # Vitesse de déplacement
    15: ["cAddAttribute", 912, 22, 0.60, True, 947, 0.60],  # Radius
    16: ["cMulAttribute", 912, 101, 0.90, True, 947, 0.90],  # Temps d'entrainement
    # Archer tech
    17: ["cAddAttribute", 900, 9, "256 * 3 + 2", special_case_8, 936, "256 * 3 + 2", 944, "256 * 3 + 2", 923,
         "256 * 3 + 2"],
    18: ["cMulAttribute", 900, 10, 0.85, special_case_8, 936, 0.85, 944, 0.85, 923, 0.85],
    19: ["cAddAttribute", 900, 0, 10, special_case_8, 936, 10, 944, 10, 923, 10],
    20: ["cAddAttribute", 900, 12, 2, special_case_9, 936, 2, 944, 2, 1, 923, 2],
    21: ["cAddAttribute", 900, 22, 0.10, special_case_8, 936, 0.10, 944, 0.10, 923, 0.10],
    22: ["cAddAttribute", 900, 102, 2, special_case_9, 936, 2, 944, 2, 107, 923, 2],
    23: ["cMulAttribute", 900, 101, 0.90, special_case_8, 936, 0.90, 944, 0.90, 923, 0.90],
    # Siege upgrade
    24: ["cAddAttribute", 955, 9, "256 * 3 + 2", special_case_11, 913, "256 * 4 + 2", 954, "256 * 3 + 2",
         UnitInfo.ORGAN_GUN.ID, "256 * 3 + 2", UnitInfo.ELITE_ORGAN_GUN.ID, "256 * 3 + 2"],  # Damage siege
    25: ["cMulAttribute", 913, 10, 0.85, special_case_11, 954, 0.85, 955, 0.85,
         UnitInfo.ORGAN_GUN.ID, 0.85, UnitInfo.ELITE_ORGAN_GUN.ID, 0.85],  # Reload time
    26: ["cMulAttribute", 913, 5, 1.15, special_case_11, 42, 1.15, 955, 1.15,
         UnitInfo.ORGAN_GUN.ID, 1.15, UnitInfo.ELITE_ORGAN_GUN.ID, 1.15],  # Move speed
    27: ["cMulAttribute", 42, 13, 1.15, False],  # Temps de déploiement trebs
    28: ["cAddAttribute", 913, 12, 1, special_case_12, 954, 1, 955, 1, 1258, 422, 548, "cSetAttribute", 0, 8,
         "256*4 + 1", UnitInfo.ORGAN_GUN.ID, UnitInfo.ELITE_ORGAN_GUN.ID],  # Max range + armure bélier + organ guns range
    29: ["cMulAttribute", 913, 22, 1.10, special_case_11, 954, 1.10, 955, 1.10,
         UnitInfo.ORGAN_GUN.ID, 1.10, UnitInfo.ELITE_ORGAN_GUN.ID, 1.10],  # AOE
    30: ["cAddAttribute", 913, 102, 1, special_case_13, 954, 1, 955, 1, 107, 1258, 422, 548, 0, 0, 235, "cSetAttribute",
         UnitInfo.ORGAN_GUN.ID, UnitInfo.ELITE_ORGAN_GUN.ID],  # Nombre de projectile + PV bélier + organ guns
    31: ["cMulAttribute", 913, 101, 0.90, special_case_11, 42, 0.10, 955, 0.90,
         UnitInfo.ORGAN_GUN.ID, 0.90, UnitInfo.ELITE_ORGAN_GUN.ID, 0.90],  # Temps de construction
    # Eco tech
    # xsEffectAmount(cModResource, cAttributeStone, cSetAttribute, 50, -1);
    32: ["cAddAttribute", 904, None, None, None],
    33: ["cAddAttribute", 904, None, None, None],
    34: ["cAddAttribute", 904, None, None, None],
    35: ["cAddAttribute", 904, None, None, None],
    36: ["cAddAttribute", 904, None, None, None],
    37: ["cAddAttribute", 904, None, None, None],
    # Production bonus via Task 156
    # Format : [0]=ignoré, [1]=ignoré, [2]=None, [3]=valeur_XS (nb spawn), [4]=type
    # Les unit IDs viennent de production_units ci-dessous
    38: ["cTaskTypeExtraSpawn", None, None, 1, special_case_10],  # infanterie
    39: ["cTaskTypeExtraSpawn", None, None, 1, special_case_10],  # cavalerie
    40: ["cTaskTypeExtraSpawn", None, None, 1, special_case_10],  # archerie
    41: ["cTaskTypeExtraSpawn", None, None, 1, special_case_10],  # siège
}

# Compteurs UNUSED_RESOURCE qui s'incrémentent à chaque recherche (ProductivityResource)
production_counters = {
    38: Attribute.UNUSED_RESOURCE_129,
    39: Attribute.UNUSED_RESOURCE_130,
    40: Attribute.UNUSED_RESOURCE_131,
    41: Attribute.UNUSED_RESOURCE_132,
}

# Listes de prototypes d'unités par catégorie pour la Task 156
production_units = {
    # ------------------------------------------------------------------ INFANTERIE
    38: [
        # Ligne milice
        UnitInfo.MILITIA.ID, UnitInfo.MAN_AT_ARMS.ID, UnitInfo.HEAVY_SWORDSMAN.ID,
        UnitInfo.LONG_SWORDSMAN.ID, UnitInfo.TWO_HANDED_SWORDSMAN.ID, UnitInfo.CHAMPION.ID,
        # Ligne piquier
        UnitInfo.SPEARMAN.ID, UnitInfo.PIKEMAN.ID, UnitInfo.HALBERDIER.ID, UnitInfo.HEAVY_PIKEMAN.ID,
        UnitInfo.SPEARMAN_DONJON.ID, UnitInfo.PIKEMAN_DONJON.ID, UnitInfo.HALBERDIER_DONJON.ID,
        # Ligne aigle
        UnitInfo.EAGLE_SCOUT.ID, UnitInfo.EAGLE_WARRIOR.ID, UnitInfo.ELITE_EAGLE_WARRIOR.ID,
        # Autres standards
        UnitInfo.EASTERN_SWORDSMAN.ID,
        # Uniques infanterie
        UnitInfo.TEUTONIC_KNIGHT.ID, UnitInfo.ELITE_TEUTONIC_KNIGHT.ID,
        UnitInfo.WOAD_RAIDER.ID, UnitInfo.ELITE_WOAD_RAIDER.ID,
        UnitInfo.HUSKARL.ID, UnitInfo.ELITE_HUSKARL.ID, UnitInfo.HUSKARL_BARRACKS.ID, UnitInfo.ELITE_HUSKARL_BARRACKS.ID,
        UnitInfo.BERSERK.ID, UnitInfo.ELITE_BERSERK.ID,
        UnitInfo.JAGUAR_WARRIOR.ID, UnitInfo.ELITE_JAGUAR_WARRIOR.ID,
        UnitInfo.THROWING_AXEMAN.ID, UnitInfo.ELITE_THROWING_AXEMAN.ID,
        UnitInfo.SAMURAI.ID, UnitInfo.ELITE_SAMURAI.ID,
        UnitInfo.CONDOTTIERO.ID, UnitInfo.CONDOTTIERO_PLACEHOLDER.ID,
        UnitInfo.KAMAYUK.ID, UnitInfo.ELITE_KAMAYUK.ID,
        UnitInfo.SHOTEL_WARRIOR.ID, UnitInfo.ELITE_SHOTEL_WARRIOR.ID,
        UnitInfo.KARAMBIT_WARRIOR.ID, UnitInfo.ELITE_KARAMBIT_WARRIOR.ID,
        UnitInfo.OBUCH.ID, UnitInfo.ELITE_OBUCH.ID,
        UnitInfo.CHAKRAM_THROWER.ID, UnitInfo.ELITE_CHAKRAM_THROWER.ID,
        UnitInfo.FLEMISH_MILITIA.ID, UnitInfo.FLEMISH_MILITIA_MALE.ID, UnitInfo.FLEMISH_MILITIA_FEMALE.ID,
        UnitInfo.URUMI_SWORDSMAN.ID, UnitInfo.ELITE_URUMI_SWORDSMAN.ID,
        UnitInfo.SERJEANT.ID, UnitInfo.ELITE_SERJEANT.ID, UnitInfo.SERJEANT_DONJON.ID, UnitInfo.ELITE_SERJEANT_DONJON.ID,
        UnitInfo.JIAN_SWORDSMAN.ID, UnitInfo.JIAN_SWORDSMAN_TWO_HANDED.ID,
        UnitInfo.GHULAM.ID, UnitInfo.ELITE_GHULAM.ID,
        UnitInfo.KONNIK_DISMOUNTED.ID, UnitInfo.ELITE_KONNIK_DISMOUNTED.ID,
        UnitInfo.KONNIK_KREPOST.ID, UnitInfo.ELITE_KONNIK_KREPOST.ID,
        UnitInfo.IBIRAPEMA_WARRIOR.ID, UnitInfo.ELITE_IBIRAPEMA_WARRIOR.ID,
        UnitInfo.TEMPLE_GUARD.ID, UnitInfo.ELITE_TEMPLE_GUARD.ID,
        UnitInfo.CHAMPI_WARRIOR.ID, UnitInfo.ELITE_CHAMPI_WARRIOR.ID,
        UnitInfo.HOPLITE.ID, UnitInfo.ELITE_HOPLITE.ID, UnitInfo.HOPLITE_WITH_XYPHOS.ID, UnitInfo.ELITE_HOPLITE_WITH_XYPHOS.ID,
        UnitInfo.PHALANGITE.ID, UnitInfo.ELITE_PHALANGITE.ID,
        UnitInfo.RHOMPHAIA_WARRIOR.ID, UnitInfo.ELITE_RHOMPHAIA_WARRIOR.ID,
        UnitInfo.SPARABARA.ID, UnitInfo.MERCENARY_HOPLITE.ID, UnitInfo.MERCENARY_PELTAST.ID, UnitInfo.SACRED_BAND.ID,
        UnitInfo.EKDROMOS.ID, UnitInfo.SAKAN_AXEMAN.ID, UnitInfo.SICKLE_WARRIOR.ID,
        UnitInfo.GUECHA_WARRIOR.ID, UnitInfo.ELITE_GUECHA_WARRIOR.ID,
        UnitInfo.KONA.ID, UnitInfo.ELITE_KONA.ID,
        UnitInfo.SANNAHYA.ID, UnitInfo.ELITE_SANNAHYA.ID,
        UnitInfo.LEGIONARY.ID, UnitInfo.IMPERIAL_LEGIONARY.ID,
        UnitInfo.QIZILBASH_WARRIOR.ID, UnitInfo.ELITE_QIZILBASH_WARRIOR.ID,
        UnitInfo.MONASPA.ID, UnitInfo.ELITE_MONASPA.ID,
        UnitInfo.WHITE_FEATHER_GUARD.ID, UnitInfo.ELITE_WHITE_FEATHER_GUARD.ID,
        UnitInfo.LIAO_DAO.ID, UnitInfo.ELITE_LIAO_DAO.ID,
        UnitInfo.IMMORTAL_MELEE.ID, UnitInfo.ELITE_IMMORTAL_MELEE.ID,
        UnitInfo.NORSE_WARRIOR.ID, UnitInfo.AMAZON_WARRIOR.ID,
    ],
    # ------------------------------------------------------------------ CAVALERIE
    39: [
        # Ligne éclaireur
        UnitInfo.SCOUT_CAVALRY.ID, UnitInfo.LIGHT_CAVALRY.ID, UnitInfo.HUSSAR.ID, UnitInfo.WINGED_HUSSAR.ID,
        # Ligne chevalier
        UnitInfo.KNIGHT.ID, UnitInfo.CAVALIER.ID, UnitInfo.PALADIN.ID,
        # Ligne chameau
        UnitInfo.CAMEL_RIDER.ID, UnitInfo.HEAVY_CAMEL_RIDER.ID, UnitInfo.IMPERIAL_CAMEL_RIDER.ID,
        UnitInfo.CAMEL.ID, UnitInfo.BACTRIAN_CAMEL.ID, UnitInfo.CAMEL_SCOUT.ID,
        UnitInfo.MAMELUKE.ID, UnitInfo.ELITE_MAMELUKE.ID,
        # Éléphants de guerre
        UnitInfo.BATTLE_ELEPHANT.ID, UnitInfo.ELITE_BATTLE_ELEPHANT.ID,
        UnitInfo.WAR_ELEPHANT.ID, UnitInfo.ELITE_WAR_ELEPHANT.ID,
        # Uniques cavalerie
        UnitInfo.CATAPHRACT.ID, UnitInfo.ELITE_CATAPHRACT.ID,
        UnitInfo.BOYAR.ID, UnitInfo.ELITE_BOYAR.ID,
        UnitInfo.TARKAN.ID, UnitInfo.ELITE_TARKAN.ID, UnitInfo.TARKAN_STABLE.ID, UnitInfo.ELITE_TARKAN_STABLE.ID,
        UnitInfo.KONNIK.ID, UnitInfo.ELITE_KONNIK.ID,
        UnitInfo.MAGYAR_HUSZAR.ID, UnitInfo.ELITE_MAGYAR_HUSZAR.ID,
        UnitInfo.STEPPE_LANCER.ID, UnitInfo.ELITE_STEPPE_LANCER.ID,
        UnitInfo.SHRIVAMSHA_RIDER.ID, UnitInfo.ELITE_SHRIVAMSHA_RIDER.ID,
        UnitInfo.RATHA_MELEE.ID, UnitInfo.ELITE_RATHA_MELEE.ID,
        UnitInfo.COUSTILLIER.ID, UnitInfo.ELITE_COUSTILLIER.ID,
        UnitInfo.CRUSADER_KNIGHT.ID,
        UnitInfo.CAMEL_RAIDER.ID,
        UnitInfo.FIRE_LANCER.ID, UnitInfo.ELITE_FIRE_LANCER.ID,
        UnitInfo.TIGER_CAVALRY.ID, UnitInfo.ELITE_TIGER_CAVALRY.ID,
        UnitInfo.HEI_GUANG_CAVALRY.ID, UnitInfo.HEAVY_HEI_GUANG_CAVALRY.ID,
        UnitInfo.SAVAR.ID,
        UnitInfo.CHAMPI_SCOUT.ID,
        UnitInfo.IRON_PAGODA.ID, UnitInfo.ELITE_IRON_PAGODA.ID,
        UnitInfo.COMPANION_CAVALRY.ID, UnitInfo.ELITE_COMPANION_CAVALRY.ID,
        UnitInfo.GREEK_NOBLE_CAVALRY.ID,
        UnitInfo.HIPPEUS.ID, UnitInfo.ELITE_HIPPEUS.ID, UnitInfo.HIPPEUS_WITH_AURA.ID, UnitInfo.ELITE_HIPPEUS_WITH_AURA.ID,
        UnitInfo.STRATEGOS.ID, UnitInfo.ELITE_STRATEGOS.ID,
        UnitInfo.STRATEGOS_WITH_TAXIARCHS.ID, UnitInfo.ELITE_STRATEGOS_WITH_TAXIARCHS.ID,
        UnitInfo.SOGDIAN_CATAPHRACT.ID,
        UnitInfo.SCYTHIAN_AXE_CAVALRY.ID,
        UnitInfo.LYSANDERS_RAIDER.ID,
        UnitInfo.MOUNTED_SAMURAI.ID,
        UnitInfo.KHAN.ID,
        UnitInfo.CENTURION.ID, UnitInfo.ELITE_CENTURION.ID, UnitInfo.IMPERIAL_CENTURION.ID,
        UnitInfo.XOLOTL_WARRIOR.ID,
        UnitInfo.WAR_CHARIOT_ANTIQUITY.ID, UnitInfo.ELITE_WAR_CHARIOT_ANTIQUITY.ID,
        UnitInfo.WAR_CHARIOT_FOCUS_FIRE.ID, UnitInfo.WAR_CHARIOT_BARRAGE.ID,
        UnitInfo.BOLAS_RIDER.ID, UnitInfo.ELITE_BOLAS_RIDER.ID,
        UnitInfo.TARANTINE_CAVALRY.ID,
    ],
    # ------------------------------------------------------------------ ARCHERIE / DISTANCE
    40: [
        # Ligne archer
        UnitInfo.ARCHER.ID, UnitInfo.CROSSBOWMAN.ID, UnitInfo.ARBALESTER.ID,
        # Ligne tirailleur
        UnitInfo.SKIRMISHER.ID, UnitInfo.ELITE_SKIRMISHER.ID, UnitInfo.IMPERIAL_SKIRMISHER.ID,
        # Ligne archer à cheval
        UnitInfo.CAVALRY_ARCHER.ID, UnitInfo.HEAVY_CAVALRY_ARCHER.ID,
        # Canonnière à main
        UnitInfo.HAND_CANNONEER.ID,
        # Uniques à distance
        UnitInfo.LONGBOWMAN.ID, UnitInfo.ELITE_LONGBOWMAN.ID,
        UnitInfo.CHU_KO_NU.ID, UnitInfo.ELITE_CHU_KO_NU.ID,
        UnitInfo.MANGUDAI.ID, UnitInfo.ELITE_MANGUDAI.ID,
        UnitInfo.SLINGER.ID,
        UnitInfo.PLUMED_ARCHER.ID, UnitInfo.ELITE_PLUMED_ARCHER.ID,
        UnitInfo.RATTAN_ARCHER.ID, UnitInfo.ELITE_RATTAN_ARCHER.ID,
        UnitInfo.GENOESE_CROSSBOWMAN.ID, UnitInfo.ELITE_GENOESE_CROSSBOWMAN.ID,
        UnitInfo.GENITOUR.ID, UnitInfo.ELITE_GENITOUR.ID, UnitInfo.GENITOUR_ORIGINAL.ID, UnitInfo.ELITE_GENITOUR_ORIGINAL.ID,
        UnitInfo.GBETO.ID, UnitInfo.ELITE_GBETO.ID,
        UnitInfo.CAMEL_ARCHER.ID, UnitInfo.ELITE_CAMEL_ARCHER.ID,
        UnitInfo.ARAMBAI.ID, UnitInfo.ELITE_ARAMBAI.ID,
        UnitInfo.ELEPHANT_ARCHER.ID, UnitInfo.ELITE_ELEPHANT_ARCHER.ID,
        UnitInfo.BALLISTA_ELEPHANT.ID, UnitInfo.ELITE_BALLISTA_ELEPHANT.ID,
        UnitInfo.KIPCHAK.ID, UnitInfo.ELITE_KIPCHAK.ID, UnitInfo.ELITE_KIPCHAK_CUMAN_MERCENARIES.ID,

        UnitInfo.JANISSARY.ID, UnitInfo.ELITE_JANISSARY.ID, UnitInfo.ROYAL_JANISSARY.ID,
        UnitInfo.RATHA_RANGED.ID, UnitInfo.ELITE_RATHA_RANGED.ID,
        UnitInfo.FIRE_ARCHER.ID, UnitInfo.ELITE_FIRE_ARCHER.ID,
        UnitInfo.COMPOSITE_BOWMAN.ID, UnitInfo.ELITE_COMPOSITE_BOWMAN.ID,
        UnitInfo.IMMORTAL_RANGED.ID, UnitInfo.ELITE_IMMORTAL_RANGED.ID,

        UnitInfo.CONQUISTADOR.ID, UnitInfo.ELITE_CONQUISTADOR.ID,
        UnitInfo.HUSSITE_WAGON.ID, UnitInfo.ELITE_HUSSITE_WAGON.ID,
        UnitInfo.AMAZON_ARCHER.ID,
        UnitInfo.BACTRIAN_ARCHER.ID, UnitInfo.CRETAN_ARCHER.ID, UnitInfo.RHODIAN_SLINGER.ID,
        UnitInfo.SCYTHIAN_HORSE_ARCHER.ID, UnitInfo.ELITE_SCYTHIAN_HORSE_ARCHER.ID,
        UnitInfo.PATTIYODHA_LONGBOWMAN.ID, UnitInfo.ELITE_PATTIYODHA_LONGBOWMAN.ID,
        UnitInfo.BLACKWOOD_ARCHER.ID, UnitInfo.ELITE_BLACKWOOD_ARCHER.ID,
        UnitInfo.XIANBEI_RAIDER.ID,
    ],
    # ------------------------------------------------------------------ SIÈGE
    41: [
        # Ligne mangonneau/onagre
        UnitInfo.MANGONEL.ID, UnitInfo.ONAGER.ID, UnitInfo.SIEGE_ONAGER.ID,
        # Ligne scorpion
        UnitInfo.SCORPION.ID, UnitInfo.HEAVY_SCORPION.ID,
        # Ligne trébuchet
        UnitInfo.TREBUCHET.ID, UnitInfo.TREBUCHET_PACKED.ID, UnitInfo.MOUNTED_TREBUCHET.ID, UnitInfo.TRACTION_TREBUCHET.ID,
        # Ligne bélier
        UnitInfo.BATTERING_RAM.ID, UnitInfo.CAPPED_RAM.ID, UnitInfo.SIEGE_RAM.ID,
        # Canon / bombarde
        UnitInfo.BOMBARD_CANNON.ID, UnitInfo.HOUFNICE.ID,
        # Autres engins de siège
        UnitInfo.SIEGE_TOWER.ID,
        UnitInfo.FLAMETHROWER.ID,
        UnitInfo.SIEGE_ELEPHANT.ID,
        UnitInfo.ROCKET_CART.ID, UnitInfo.HEAVY_ROCKET_CART.ID,
        UnitInfo.GRENADIER.ID,
        UnitInfo.PETARD.ID,
        UnitInfo.ORGAN_GUN.ID, UnitInfo.ELITE_ORGAN_GUN.ID,
        UnitInfo.WAR_WAGON.ID, UnitInfo.ELITE_WAR_WAGON.ID
    ],
}

Techno_message = {
    # ----------------- Tech infantry
    1: "Upgrade infantry damage <cost>.\n Give +1 damages to your infantries units.\nYou can make this upgrade 3 times.",
    2: "Upgrade infantry hitpoint <cost>.\n Give +10 hitpoints to your infantries units.\nYou can make this upgrade 3 times.",
    3: "Upgrade infantry attack speed <cost>\n Infantries attack 5% faster.\nYou can make this upgrade 3 times.",
    4: "Upgrade infantry armor <cost>\n Give +1 armor and piercing armor to your infantries units.\nYou can make this upgrade 3 times.",
    5: "Upgrade infantry health regeneration <cost>.\n Infantry heal +10 hp per minutes.\nYou can make this upgrade 3 times.",
    6: "Upgrade infantry radius attack <cost>.\n Infantry gain 0.10 radius attack.\nYou can make this upgrade 3 times.",
    7: "Upgrade infantry movement speed <cost>.\nInfantry move 5% faster\nYou can make this upgrade 3 times.",
    8: "Reduce the training time of infantry units <cost>.\n Infantry units (Unique units included) are produced 15% faster.\nYou can make this upgrade 3 times.",
    # -----------------------------------------------------------
    9: "Upgrade cavalry attack <cost>.\n Give +2 attacks to your cavalry units (elephant included)\nYou can make this upgrade 3 times.",
    10: "Upgrade cavalry armor <cost>.\n Give +3 armors and piercing armor to cavalry units (elephant included)\nYou can make this upgrade 3 times.",
    11: "Upgrade cavalry hitpoints <cost>.\n Cavalry units gain 20% hitpoints (elephant included).\nYou can make this upgrade 3 times.",
    12: "Upgrade cavalry attack range <cost>.\n Give 0.50 range to cavalry attack (elephant included)\nYou can make this upgrade 3 times.",
    13: "Upgrade cavalry regeneration <cost>.\n Cavalry Heal 30 HP per minutes(elephant included).\nYou can make this upgrade 3 times.",
    14: "Upgrade cavalry movement speed <cost>.\n Cavalry move 10% faster(elephant included)\nYou can make this upgrade 3 times.",
    15: "Upgrade cavalry line of sight <cost>.\n Cavalry gain 0.60 attack radius (elephant included)\nYou can make this upgrade 3 times.",
    16: "Reduce the training time of cavalry units <cost>\nCavalry units are trained 10% faster (elephant and unique units included).\nYou can make this upgrade 3 times.",
    # ---------------------------------------------------------------------------------------------------------------------------------------------
    17: "Upgrade ranged units damage <cost>.\nGive +2 attacks to every range units\nYou can make this upgrade 3 times.",
    18: "Upgrade ranged units attack speed <cost>.\nRanged units attack 15% faster.\nYou can make this upgrade 3 times.",
    19: "Upgrade ranged units hitpoints <cost>\nRanged units gain +10 HP.\nYou can make this upgrade 3 times.",
    20: "Upgrade ranged units range <cost>\nRanged units gain +2 range and line of sight\nYou can make this upgrade 3 times.",
    21: "Upgrade ranged units attack radius <cost>\nRanged units gain 0.10 radius attack.\nYou can make this upgrade 3 times.",
    22: "Give +2 projectile to ranged units <cost>.\nRanged units gain +2 projectile.\nYou can make this upgrade 3 times.",
    23: "Reduce ranged units training time <cost>\nRanged units (unique units included) are train 10% faster.\nYou can make this upgrade 3 times.",
    # ---------------------------------------------------------------------------------------------------------------------------------------------
    24: "Upgrade siege attack <cost>\n Give +2 attacks to every siege units.\nYou can make this upgrade 3 times.",
    25: "Upgrade siege attack speed <cost>\n Siege weapon attack 15% faster.\nYou can make this upgrade 3 times.",
    26: "Upgrade siege movement speed <cost>\n Siege weapon move 15% faster.\nYou can make this upgrade 3 times.",
    27: "Upgrade trebuchet unpack speed <cost>\n Trebuchet unpack 15% faster.\nYou can make this upgrade 3 times.",
    28: "Upgrade siege ranged and ram HP <cost>\n Sieges weapons gain +1 range except rams who gain +1 melee armor instead .\nYou can make this upgrade 3 times.",
    29: "Upgrade siege blast <cost>\nSiege weapons gain +10% blastwidth.\nYou can make this upgrade 3 times.",
    30: "Give +1 projectile to siege weapons <cost>\nSiege weapons gain +1 projectile except rams who gain 235 HP instead.\nYou can make this upgrade 3 times.",
    31: "Reduce siege construction time <cost>\nSiege weapon are builded 10% faster(Unique units included).\nYou can make this upgrade 4 times.",
    # ---------------------------------------------------------------------------------------------------------------------------------------------
    32: "Upgrade Gold production from relics <cost>.\nYour relic produce +45 gold per minute.\nYou can make this upgrade 5 times.",
    33: "Upgrade Wood production from relics <cost>\nYour relic produce +40 wood per minute.\nYou can make this upgrade 5 times.",
    34: "Upgrade Food production from relics <cost>\nYour relic produce +40 food per minute.\nYou can make this upgrade 5 times.",
    35: "Reduce the cost of relics <cost>.\nReduce the price of relics by 20%.\nYou can make this upgrade 3 times.",
    36: "Upgrade garrison capacity of monastery <cost>\n Monastery can hold +10 relics in garrison.\nYou can make this upgrade 4 times.",
    37: "Increase population population <cost>\nYou gain +50 population.\nYou can make this upgrade 3 times.",
    38: "Infantry recruitment <cost>.\nWhen any infantry unit is trained, 1 additional infantry unit spawns from the same source.\nCan be upgraded 3 times (stacks, up to +3 extra per training).",
    39: "Cavalry recruitment <cost>.\nWhen any cavalry unit is trained, 1 additional cavalry unit spawns from the same source.\nCan be upgraded 3 times (stacks, up to +3 extra per training).",
    40: "Ranged recruitment <cost>.\nWhen any ranged unit is trained, 1 additional ranged unit spawns from the same source.\nCan be upgraded 3 times (stacks, up to +3 extra per training).",
    41: "Siege recruitment <cost>.\nWhen any siege unit is trained, 1 additional siege unit spawns from the same source.\nCan be upgraded 3 times (stacks, up to +3 extra per training).",
}

###########################################################################################################################################################################################################################################
#
#
#
#
#
#                                                                   Séparation, la suite c'est le TRADE WORKSHOP
#                                                                   Separation, next part is the TRADE WORKSHOP
#
#
#
#
#
###########################################################################################################################################################################################################################################
not_available_msg = "This spot has no mission, but it could be yours mission here\n Contact Maselia via steam or discord"

INT_DICT_DESC = {}

for k in range(2, 10):
    INT_DICT_DESC[k] = {
        "text": not_available_msg,
        "level": quantity_number_5000,
    }

ADV_DICT_DESC = {
    1: {
        "text": (
            "Advance evergreen exposition, Author: Maselia.\n"
            "This is the very first mission made for this map, mostly classic units "
            "but you will have to handle a few custom units and boss.\n"
            "Starting relics = 4, starting RES 800W, 800F, 800G, 1000S."
        ),
        "level": quantity_number_1,
    },
    2: {
        "text": (
            "Advance flight of the crested lit, Author: Maselia.\n"
            "This mission is composed of classic units with a few custom units beside rams"
            "that act has mini boss.\n"
            "Starting relics = 2, starting RES 600W, 1200F, 1300G, 600S."
        ),
        "level": quantity_number_1,
    },
}

for k in range(3, 10):
    ADV_DICT_DESC[k] = {
        "text": not_available_msg,
        "level": quantity_number_5000,
    }

EXP_DICT_DESC = {}

for k in range(2, 10):
    EXP_DICT_DESC[k] = {
        "text": not_available_msg,
        "level": quantity_number_5000,
    }