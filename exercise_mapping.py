#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Sistema de mapeamento de exercícios para organização de vídeos
Baseado no arquivo TOP_200_Exercícios.md
"""

import json
import re
from pathlib import Path

class ExerciseMapper:
    def __init__(self):
        self.exercises = self._load_exercises()
    
    def _load_exercises(self):
        """Carrega a lista de exercícios do arquivo markdown"""
        exercises = {}
        
        # Mapeamento baseado no TOP_200_Exercícios.md
        exercises_data = {
            # PERNAS & GLÚTEOS (001-040)
            1: {"pt": "Agachamento", "en": "Squat", "category": "pernas", "equipment": ["Barra", "Halteres", "Peso Corporal", "Smith Machine"]},
            2: {"pt": "Agachamento com Barra nas Costas", "en": "Barbell Back Squat", "category": "pernas", "equipment": ["Barra"]},
            3: {"pt": "Agachamento Frontal", "en": "Front Squat", "category": "pernas", "equipment": ["Barra"]},
            4: {"pt": "Agachamento Goblet", "en": "Goblet Squat", "category": "pernas", "equipment": ["Halter", "Kettlebell"]},
            5: {"pt": "Agachamento Hack", "en": "Hack Squat", "category": "pernas", "equipment": ["Máquina Hack"]},
            6: {"pt": "Leg Press", "en": "Leg Press", "category": "pernas", "equipment": ["Máquina Leg Press"]},
            7: {"pt": "Agachamento Búlgaro", "en": "Bulgarian Split Squat", "category": "pernas", "equipment": ["Halteres", "Barra", "Peso Corporal"]},
            8: {"pt": "Afundo", "en": "Lunge", "category": "pernas", "equipment": ["Halteres", "Barra", "Peso Corporal"]},
            9: {"pt": "Afundo Caminhando", "en": "Walking Lunge", "category": "pernas", "equipment": ["Halteres", "Barra", "Peso Corporal"]},
            10: {"pt": "Afundo Reverso", "en": "Reverse Lunge", "category": "pernas", "equipment": ["Halteres", "Barra", "Peso Corporal"]},
            11: {"pt": "Agachamento no Smith", "en": "Smith Machine Squat", "category": "pernas", "equipment": ["Smith Machine"]},
            12: {"pt": "Levantamento Terra Romeno", "en": "Romanian Deadlift", "category": "pernas", "equipment": ["Barra", "Halteres"]},
            13: {"pt": "Levantamento Terra", "en": "Deadlift", "category": "pernas", "equipment": ["Barra"]},
            14: {"pt": "Stiff", "en": "Stiff Leg Deadlift", "category": "pernas", "equipment": ["Barra", "Halteres"]},
            15: {"pt": "Levantamento Terra Sumô", "en": "Sumo Deadlift", "category": "pernas", "equipment": ["Barra"]},
            16: {"pt": "Elevação de Quadril", "en": "Hip Thrust", "category": "pernas", "equipment": ["Barra", "Halteres", "Peso Corporal", "Smith Machine"]},
            17: {"pt": "Elevação de Quadril com Barra", "en": "Barbell Hip Thrust", "category": "pernas", "equipment": ["Barra"]},
            18: {"pt": "Ponte de Glúteo", "en": "Glute Bridge", "category": "pernas", "equipment": ["Barra", "Halteres", "Peso Corporal"]},
            19: {"pt": "Subida no Banco", "en": "Step-Up", "category": "pernas", "equipment": ["Halteres", "Barra", "Peso Corporal"]},
            20: {"pt": "Agachamento no Caixote", "en": "Box Squat", "category": "pernas", "equipment": ["Barra", "Halteres"]},
            21: {"pt": "Extensão de Pernas", "en": "Leg Extension", "category": "pernas", "equipment": ["Máquina Extensora"]},
            22: {"pt": "Extensão de Pernas Unilateral", "en": "Single Leg Extension", "category": "pernas", "equipment": ["Máquina Extensora"]},
            23: {"pt": "Mesa Flexora Sentado", "en": "Seated Leg Curl", "category": "pernas", "equipment": ["Máquina Flexora Sentada"]},
            24: {"pt": "Mesa Flexora Deitado", "en": "Lying Leg Curl", "category": "pernas", "equipment": ["Máquina Flexora Deitada"]},
            25: {"pt": "Mesa Flexora em Pé", "en": "Standing Leg Curl", "category": "pernas", "equipment": ["Máquina Flexora em Pé"]},
            26: {"pt": "Flexão Nórdica de Posterior", "en": "Nordic Hamstring Curl", "category": "pernas", "equipment": ["Peso Corporal"]},
            27: {"pt": "Good Morning", "en": "Good Morning", "category": "pernas", "equipment": ["Barra"]},
            28: {"pt": "Coice no Cabo", "en": "Cable Kickback", "category": "pernas", "equipment": ["Cabo", "Polia"]},
            29: {"pt": "Abdução de Quadril na Máquina", "en": "Hip Abduction Machine", "category": "pernas", "equipment": ["Máquina Abdutora"]},
            30: {"pt": "Adução de Quadril na Máquina", "en": "Hip Adduction Machine", "category": "pernas", "equipment": ["Máquina Adutora"]},
            31: {"pt": "Afundo no Smith", "en": "Smith Machine Lunge", "category": "pernas", "equipment": ["Smith Machine"]},
            32: {"pt": "Elevação de Quadril no Smith", "en": "Smith Machine Hip Thrust", "category": "pernas", "equipment": ["Smith Machine"]},
            33: {"pt": "Agachamento Pistola", "en": "Pistol Squat", "category": "pernas", "equipment": ["Peso Corporal"]},
            34: {"pt": "Isometria na Parede", "en": "Wall Sit", "category": "pernas", "equipment": ["Peso Corporal"]},
            35: {"pt": "Agachamento com Salto", "en": "Jump Squat", "category": "pernas", "equipment": ["Peso Corporal"]},
            36: {"pt": "Afundo Curtsy", "en": "Curtsy Lunge", "category": "pernas", "equipment": ["Halteres", "Peso Corporal"]},
            37: {"pt": "Hack Squat Reverso", "en": "Reverse Hack Squat", "category": "pernas", "equipment": ["Máquina Hack"]},
            38: {"pt": "Agachamento Pendular", "en": "Pendulum Squat", "category": "pernas", "equipment": ["Máquina Pendular"]},
            39: {"pt": "Frog Pump", "en": "Frog Pump", "category": "pernas", "equipment": ["Peso Corporal", "Halter"]},
            40: {"pt": "Pull Through no Cabo", "en": "Cable Pull Through", "category": "pernas", "equipment": ["Cabo", "Polia"]},
            
            # PEITO (041-070)
            41: {"pt": "Supino Reto", "en": "Bench Press", "category": "peito", "equipment": ["Barra", "Halteres"]},
            42: {"pt": "Supino Reto com Barra", "en": "Barbell Bench Press", "category": "peito", "equipment": ["Barra"]},
            43: {"pt": "Supino Reto com Halteres", "en": "Dumbbell Bench Press", "category": "peito", "equipment": ["Halteres"]},
            44: {"pt": "Supino Inclinado", "en": "Incline Bench Press", "category": "peito", "equipment": ["Barra", "Halteres"]},
            45: {"pt": "Supino Declinado", "en": "Decline Bench Press", "category": "peito", "equipment": ["Barra", "Halteres"]},
            46: {"pt": "Supino Inclinado com Halteres", "en": "Incline Dumbbell Press", "category": "peito", "equipment": ["Halteres"]},
            47: {"pt": "Chest Press na Máquina", "en": "Chest Press Machine", "category": "peito", "equipment": ["Máquina Chest Press"]},
            48: {"pt": "Flexão de Braços", "en": "Push-Up", "category": "peito", "equipment": ["Peso Corporal"]},
            49: {"pt": "Flexão Aberta", "en": "Wide Push-Up", "category": "peito", "equipment": ["Peso Corporal"]},
            50: {"pt": "Flexão Declinado", "en": "Decline Push-Up", "category": "peito", "equipment": ["Peso Corporal"]},
            51: {"pt": "Flexão Pliométrica", "en": "Plyometric Push-Up", "category": "peito", "equipment": ["Peso Corporal"]},
            52: {"pt": "Fly na Máquina", "en": "Chest Fly Machine", "category": "peito", "equipment": ["Máquina Fly / Pec Deck"]},
            53: {"pt": "Crucifixo com Halteres", "en": "Dumbbell Fly", "category": "peito", "equipment": ["Halteres"]},
            54: {"pt": "Crucifixo Inclinado", "en": "Incline Dumbbell Fly", "category": "peito", "equipment": ["Halteres"]},
            55: {"pt": "Crucifixo no Cabo", "en": "Cable Chest Fly", "category": "peito", "equipment": ["Cabo", "Polia"]},
            56: {"pt": "Peck Deck", "en": "Pec Deck", "category": "peito", "equipment": ["Máquina Pec Deck"]},
            57: {"pt": "Supino no Smith", "en": "Smith Machine Bench Press", "category": "peito", "equipment": ["Smith Machine"]},
            58: {"pt": "Supino no Chão", "en": "Floor Press", "category": "peito", "equipment": ["Barra", "Halteres"]},
            59: {"pt": "Supino Pegada Fechada", "en": "Close Grip Bench Press", "category": "peito", "equipment": ["Barra"]},
            60: {"pt": "Svend Press", "en": "Svend Press", "category": "peito", "equipment": ["Anilhas"]},
            61: {"pt": "Landmine Press", "en": "Landmine Press", "category": "peito", "equipment": ["Barra Landmine"]},
            62: {"pt": "Supino com Elástico", "en": "Resistance Band Chest Press", "category": "peito", "equipment": ["Elástico"]},
            63: {"pt": "Flexão Explosiva", "en": "Explosive Push-Up", "category": "peito", "equipment": ["Peso Corporal"]},
            64: {"pt": "Isometria em Flexão", "en": "Isometric Push-Up Hold", "category": "peito", "equipment": ["Peso Corporal"]},
            65: {"pt": "Flexão nas Argolas", "en": "Ring Push-Up", "category": "peito", "equipment": ["Argolas"]},
            66: {"pt": "Flexão Arqueiro", "en": "Archer Push-Up", "category": "peito", "equipment": ["Peso Corporal"]},
            67: {"pt": "Flexão Unilateral", "en": "One Arm Push-Up", "category": "peito", "equipment": ["Peso Corporal"]},
            68: {"pt": "Flexão com Bola Medicinal", "en": "Medicine Ball Push-Up", "category": "peito", "equipment": ["Bola Medicinal"]},
            69: {"pt": "Mergulho para Peito", "en": "Chest Dip", "category": "peito", "equipment": ["Paralelas"]},
            70: {"pt": "Chest Press Vertical", "en": "Machine Chest Press Vertical", "category": "peito", "equipment": ["Máquina Chest Press"]},
            
            # COSTAS (071-105) - Continuando...
            71: {"pt": "Puxada Frontal", "en": "Lat Pulldown", "category": "costas", "equipment": ["Máquina de Puxada", "Polia"]},
            72: {"pt": "Puxada Frontal Pegada Aberta", "en": "Wide Grip Lat Pulldown", "category": "costas", "equipment": ["Máquina de Puxada", "Polia"]},
            73: {"pt": "Puxada Frontal Pegada Fechada", "en": "Close Grip Lat Pulldown", "category": "costas", "equipment": ["Máquina de Puxada", "Polia"]},
            74: {"pt": "Barra Fixa", "en": "Pull-Up", "category": "costas", "equipment": ["Barra Fixa", "Peso Corporal"]},
            75: {"pt": "Barra Fixa Supinada", "en": "Chin-Up", "category": "costas", "equipment": ["Barra Fixa", "Peso Corporal"]},
            76: {"pt": "Barra Fixa Assistida", "en": "Assisted Pull-Up", "category": "costas", "equipment": ["Máquina Assistida"]},
            77: {"pt": "Barra Fixa Pegada Neutra", "en": "Neutral Grip Pull-Up", "category": "costas", "equipment": ["Barra Fixa Neutra", "Peso Corporal"]},
            78: {"pt": "Remada com Barra", "en": "Barbell Row", "category": "costas", "equipment": ["Barra"]},
            79: {"pt": "Remada Curvada", "en": "Bent Over Row", "category": "costas", "equipment": ["Barra", "Halteres"]},
            80: {"pt": "Remada com Halter", "en": "Dumbbell Row", "category": "costas", "equipment": ["Halteres"]},
            81: {"pt": "Remada Unilateral com Halter", "en": "One Arm Dumbbell Row", "category": "costas", "equipment": ["Halter"]},
            82: {"pt": "Remada Baixa no Cabo", "en": "Seated Cable Row", "category": "costas", "equipment": ["Cabo", "Polia"]},
            83: {"pt": "Remada Baixa na Máquina", "en": "Low Row Machine", "category": "costas", "equipment": ["Máquina de Remada"]},
            84: {"pt": "Remada T", "en": "T-Bar Row", "category": "costas", "equipment": ["Barra T", "Landmine"]},
            85: {"pt": "Remada com Apoio no Peito", "en": "Chest Supported Row", "category": "costas", "equipment": ["Máquina", "Halteres"]},
            86: {"pt": "Remada Pendlay", "en": "Pendlay Row", "category": "costas", "equipment": ["Barra"]},
            87: {"pt": "Remada Meadows", "en": "Meadows Row", "category": "costas", "equipment": ["Barra Landmine"]},
            88: {"pt": "Remada Invertida", "en": "Inverted Row", "category": "costas", "equipment": ["Barra", "Smith Machine", "Peso Corporal"]},
            89: {"pt": "Face Pull", "en": "Face Pull", "category": "costas", "equipment": ["Cabo", "Polia", "Corda"]},
            90: {"pt": "Pulldown Braços Estendidos", "en": "Straight Arm Pulldown", "category": "costas", "equipment": ["Cabo", "Polia"]},
            91: {"pt": "Remada Alta na Máquina", "en": "Machine High Row", "category": "costas", "equipment": ["Máquina de Remada Alta"]},
            92: {"pt": "Remada Landmine", "en": "Landmine Row", "category": "costas", "equipment": ["Barra Landmine"]},
            93: {"pt": "Remada Renegade", "en": "Renegade Row", "category": "costas", "equipment": ["Halteres", "Peso Corporal"]},
            94: {"pt": "Remada com Elástico", "en": "Resistance Band Row", "category": "costas", "equipment": ["Elástico"]},
            95: {"pt": "Dead Hang", "en": "Dead Hang", "category": "costas", "equipment": ["Barra Fixa"]},
            96: {"pt": "Barra Escapular", "en": "Scapular Pull-Up", "category": "costas", "equipment": ["Barra Fixa", "Peso Corporal"]},
            97: {"pt": "Remada Pegada Aberta", "en": "Wide Grip Row", "category": "costas", "equipment": ["Barra", "Cabo"]},
            98: {"pt": "Remada Pegada Fechada", "en": "Narrow Grip Row", "category": "costas", "equipment": ["Barra", "Cabo"]},
            99: {"pt": "Remada com Corda no Cabo", "en": "Cable Rope Row", "category": "costas", "equipment": ["Cabo", "Polia", "Corda"]},
            100: {"pt": "Remada Unilateral no Cabo", "en": "Single Arm Cable Row", "category": "costas", "equipment": ["Cabo", "Polia"]},
            101: {"pt": "Pullover na Máquina", "en": "Machine Pullover", "category": "costas", "equipment": ["Máquina Pullover"]},
            102: {"pt": "Pullover com Halter", "en": "Dumbbell Pullover", "category": "costas", "equipment": ["Halter"]},
            103: {"pt": "Pullover com Barra", "en": "Barbell Pullover", "category": "costas", "equipment": ["Barra"]},
            104: {"pt": "Anjo Reverso no Solo", "en": "Reverse Snow Angel", "category": "costas", "equipment": ["Peso Corporal"]},
            105: {"pt": "Superman Isométrico", "en": "Superman Hold", "category": "costas", "equipment": ["Peso Corporal"]},

            # OMBROS (106-135)
            106: {"pt": "Desenvolvimento de Ombros", "en": "Shoulder Press", "category": "ombros", "equipment": ["Barra", "Halteres", "Máquina"]},
            107: {"pt": "Desenvolvimento com Barra", "en": "Barbell Overhead Press", "category": "ombros", "equipment": ["Barra"]},
            108: {"pt": "Desenvolvimento com Halteres", "en": "Dumbbell Shoulder Press", "category": "ombros", "equipment": ["Halteres"]},
            109: {"pt": "Arnold Press", "en": "Arnold Press", "category": "ombros", "equipment": ["Halteres"]},
            110: {"pt": "Desenvolvimento na Máquina", "en": "Machine Shoulder Press", "category": "ombros", "equipment": ["Máquina de Ombro"]},
            111: {"pt": "Desenvolvimento Sentado", "en": "Seated Shoulder Press", "category": "ombros", "equipment": ["Barra", "Halteres", "Máquina"]},
            112: {"pt": "Desenvolvimento em Pé", "en": "Standing Shoulder Press", "category": "ombros", "equipment": ["Barra", "Halteres"]},
            113: {"pt": "Elevação Lateral", "en": "Lateral Raise", "category": "ombros", "equipment": ["Halteres", "Cabo", "Máquina"]},
            114: {"pt": "Elevação Lateral com Halteres", "en": "Dumbbell Lateral Raise", "category": "ombros", "equipment": ["Halteres"]},
            115: {"pt": "Elevação Lateral no Cabo", "en": "Cable Lateral Raise", "category": "ombros", "equipment": ["Cabo", "Polia"]},
            116: {"pt": "Elevação Frontal", "en": "Front Raise", "category": "ombros", "equipment": ["Halteres", "Barra", "Anilha", "Cabo"]},
            117: {"pt": "Elevação Frontal com Halteres", "en": "Dumbbell Front Raise", "category": "ombros", "equipment": ["Halteres"]},
            118: {"pt": "Elevação Frontal com Anilha", "en": "Plate Front Raise", "category": "ombros", "equipment": ["Anilha"]},
            119: {"pt": "Remada Alta", "en": "Upright Row", "category": "ombros", "equipment": ["Barra", "Halteres", "Cabo"]},
            120: {"pt": "Remada Alta no Cabo", "en": "Cable Upright Row", "category": "ombros", "equipment": ["Cabo", "Polia"]},
            121: {"pt": "Crucifixo Inverso", "en": "Rear Delt Fly", "category": "ombros", "equipment": ["Halteres", "Máquina"]},
            122: {"pt": "Peck Deck Inverso", "en": "Reverse Pec Deck", "category": "ombros", "equipment": ["Máquina Pec Deck"]},
            123: {"pt": "Face Pull Posterior", "en": "Face Pull Rear Delt", "category": "ombros", "equipment": ["Cabo", "Polia", "Corda"]},
            124: {"pt": "Cuban Press", "en": "Cuban Press", "category": "ombros", "equipment": ["Barra", "Halteres"]},
            125: {"pt": "Desenvolvimento Landmine", "en": "Landmine Shoulder Press", "category": "ombros", "equipment": ["Barra Landmine"]},
            126: {"pt": "Elevação em Y", "en": "Y Raise", "category": "ombros", "equipment": ["Halteres", "Cabo"]},
            127: {"pt": "Elevação em T", "en": "T Raise", "category": "ombros", "equipment": ["Halteres"]},
            128: {"pt": "Elevação em W", "en": "W Raise", "category": "ombros", "equipment": ["Halteres"]},
            129: {"pt": "Flexão Pike", "en": "Pike Push-Up", "category": "ombros", "equipment": ["Peso Corporal"]},
            130: {"pt": "Flexão em Parada de Mãos", "en": "Handstand Push-Up", "category": "ombros", "equipment": ["Peso Corporal", "Parede"]},
            131: {"pt": "Desenvolvimento com Elástico", "en": "Resistance Band Shoulder Press", "category": "ombros", "equipment": ["Elástico"]},
            132: {"pt": "Arnold Press Unilateral", "en": "Single Arm Arnold Press", "category": "ombros", "equipment": ["Halter"]},
            133: {"pt": "Elevação Lateral na Máquina", "en": "Machine Lateral Raise", "category": "ombros", "equipment": ["Máquina de Ombro"]},
            134: {"pt": "Elevação Lateral Inclinada", "en": "Leaning Lateral Raise", "category": "ombros", "equipment": ["Halter", "Cabo"]},
            135: {"pt": "Z Press", "en": "Z Press", "category": "ombros", "equipment": ["Barra", "Halteres"]},

            # BÍCEPS (136-155)
            136: {"pt": "Rosca Bíceps", "en": "Bicep Curl", "category": "biceps", "equipment": ["Barra", "Halteres", "Cabo", "Elástico"]},
            137: {"pt": "Rosca Direta com Barra", "en": "Barbell Curl", "category": "biceps", "equipment": ["Barra"]},
            138: {"pt": "Rosca com Halteres", "en": "Dumbbell Curl", "category": "biceps", "equipment": ["Halteres"]},
            139: {"pt": "Rosca Alternada", "en": "Alternating Dumbbell Curl", "category": "biceps", "equipment": ["Halteres"]},
            140: {"pt": "Rosca Martelo", "en": "Hammer Curl", "category": "biceps", "equipment": ["Halteres", "Corda no Cabo"]},
            141: {"pt": "Rosca Inclinado", "en": "Incline Dumbbell Curl", "category": "biceps", "equipment": ["Halteres", "Banco Inclinado"]},
            142: {"pt": "Rosca Scott", "en": "Preacher Curl", "category": "biceps", "equipment": ["Barra", "Halteres", "Máquina Scott"]},
            143: {"pt": "Rosca na Máquina", "en": "Machine Bicep Curl", "category": "biceps", "equipment": ["Máquina de Bíceps"]},
            144: {"pt": "Rosca no Cabo", "en": "Cable Curl", "category": "biceps", "equipment": ["Cabo", "Polia"]},
            145: {"pt": "Rosca Concentrada", "en": "Concentration Curl", "category": "biceps", "equipment": ["Halter"]},
            146: {"pt": "Rosca Spider", "en": "Spider Curl", "category": "biceps", "equipment": ["Barra", "Halteres"]},
            147: {"pt": "Rosca com Barra EZ", "en": "EZ Bar Curl", "category": "biceps", "equipment": ["Barra EZ"]},
            148: {"pt": "Rosca Invertida", "en": "Reverse Curl", "category": "biceps", "equipment": ["Barra", "Barra EZ", "Halteres"]},
            149: {"pt": "Rosca Zottman", "en": "Zottman Curl", "category": "biceps", "equipment": ["Halteres"]},
            150: {"pt": "Rosca Bayesian", "en": "Bayesian Curl", "category": "biceps", "equipment": ["Cabo", "Polia"]},
            151: {"pt": "Rosca com Elástico", "en": "Resistance Band Curl", "category": "biceps", "equipment": ["Elástico"]},
            152: {"pt": "Rosca Unilateral no Cabo", "en": "One Arm Cable Curl", "category": "biceps", "equipment": ["Cabo", "Polia"]},
            153: {"pt": "Barra Fixa para Bíceps", "en": "Chin-Up – Biceps Focus", "category": "biceps", "equipment": ["Barra Fixa", "Peso Corporal"]},
            154: {"pt": "Rosca Drag", "en": "Drag Curl", "category": "biceps", "equipment": ["Barra"]},
            155: {"pt": "Rosca Martelo Cruzada", "en": "Cross Body Hammer Curl", "category": "biceps", "equipment": ["Halteres"]},

            # TRÍCEPS (156-175)
            156: {"pt": "Tríceps no Pulley", "en": "Triceps Pushdown", "category": "triceps", "equipment": ["Cabo", "Polia", "Barra Reta"]},
            157: {"pt": "Tríceps com Corda", "en": "Rope Pushdown", "category": "triceps", "equipment": ["Cabo", "Polia", "Corda"]},
            158: {"pt": "Tríceps com Barra Reta", "en": "Straight Bar Pushdown", "category": "triceps", "equipment": ["Cabo", "Polia", "Barra Reta"]},
            159: {"pt": "Tríceps Testa no Cabo", "en": "Overhead Triceps Extension", "category": "triceps", "equipment": ["Cabo", "Polia"]},
            160: {"pt": "Tríceps Testa com Halter", "en": "Dumbbell Overhead Extension", "category": "triceps", "equipment": ["Halter"]},
            161: {"pt": "Tríceps Testa no Cabo com Corda", "en": "Cable Overhead Extension", "category": "triceps", "equipment": ["Cabo", "Polia", "Corda"]},
            162: {"pt": "Tríceps Testa", "en": "Skull Crushers", "category": "triceps", "equipment": ["Barra", "Barra EZ", "Halteres"]},
            163: {"pt": "Tríceps Testa com Barra EZ", "en": "EZ Bar Skull Crushers", "category": "triceps", "equipment": ["Barra EZ"]},
            164: {"pt": "Supino Pegada Fechada", "en": "Close Grip Bench Press", "category": "triceps", "equipment": ["Barra"]},
            165: {"pt": "Mergulho no Banco", "en": "Bench Dips", "category": "triceps", "equipment": ["Banco", "Peso Corporal"]},
            166: {"pt": "Mergulho nas Paralelas", "en": "Parallel Bar Dips", "category": "triceps", "equipment": ["Paralelas", "Peso Corporal"]},
            167: {"pt": "Tríceps na Máquina", "en": "Machine Triceps Dip", "category": "triceps", "equipment": ["Máquina de Tríceps"]},
            168: {"pt": "Coice de Tríceps", "en": "Kickback", "category": "triceps", "equipment": ["Halter"]},
            169: {"pt": "Coice de Tríceps no Cabo", "en": "Cable Kickback", "category": "triceps", "equipment": ["Cabo", "Polia"]},
            170: {"pt": "JM Press", "en": "JM Press", "category": "triceps", "equipment": ["Barra"]},
            171: {"pt": "Flexão Diamante", "en": "Diamond Push-Up", "category": "triceps", "equipment": ["Peso Corporal"]},
            172: {"pt": "Tate Press", "en": "Tate Press", "category": "triceps", "equipment": ["Halteres"]},
            173: {"pt": "Tríceps Unilateral no Pulley", "en": "Single Arm Triceps Pushdown", "category": "triceps", "equipment": ["Cabo", "Polia"]},
            174: {"pt": "Tríceps com Elástico", "en": "Resistance Band Pushdown", "category": "triceps", "equipment": ["Elástico"]},
            175: {"pt": "Tríceps Testa Declinado", "en": "Decline Skull Crushers", "category": "triceps", "equipment": ["Barra", "Barra EZ", "Halteres"]},

            # CORE / ABDÔMEN (176-200)
            176: {"pt": "Prancha", "en": "Plank", "category": "core", "equipment": ["Peso Corporal"]},
            177: {"pt": "Prancha Lateral", "en": "Side Plank", "category": "core", "equipment": ["Peso Corporal"]},
            178: {"pt": "Abdominal Crunch", "en": "Crunch", "category": "core", "equipment": ["Peso Corporal"]},
            179: {"pt": "Abdominal no Cabo", "en": "Cable Crunch", "category": "core", "equipment": ["Cabo", "Polia"]},
            180: {"pt": "Elevação de Pernas na Barra", "en": "Hanging Leg Raise", "category": "core", "equipment": ["Barra Fixa", "Peso Corporal"]},
            181: {"pt": "Elevação de Pernas no Solo", "en": "Lying Leg Raise", "category": "core", "equipment": ["Peso Corporal"]},
            182: {"pt": "Abdominal Russo", "en": "Russian Twist", "category": "core", "equipment": ["Peso Corporal", "Anilha", "Bola Medicinal"]},
            183: {"pt": "Abdominal Bicicleta", "en": "Bicycle Crunch", "category": "core", "equipment": ["Peso Corporal"]},
            184: {"pt": "Ab Wheel", "en": "Ab Wheel Rollout", "category": "core", "equipment": ["Roda Abdominal"]},
            185: {"pt": "Abdominal Tradicional", "en": "Sit-Up", "category": "core", "equipment": ["Peso Corporal"]},
            186: {"pt": "Abdominal Declinado", "en": "Decline Sit-Up", "category": "core", "equipment": ["Banco Declinado"]},
            187: {"pt": "Abdominal em V", "en": "V-Up", "category": "core", "equipment": ["Peso Corporal"]},
            188: {"pt": "Chutes Alternados", "en": "Flutter Kicks", "category": "core", "equipment": ["Peso Corporal"]},
            189: {"pt": "Mountain Climbers", "en": "Mountain Climbers", "category": "core", "equipment": ["Peso Corporal"]},
            190: {"pt": "Dead Bug", "en": "Dead Bug", "category": "core", "equipment": ["Peso Corporal"]},
            191: {"pt": "Bird Dog", "en": "Bird Dog", "category": "core", "equipment": ["Peso Corporal"]},
            192: {"pt": "Hollow Body Hold", "en": "Hollow Body Hold", "category": "core", "equipment": ["Peso Corporal"]},
            193: {"pt": "Pallof Press", "en": "Pallof Press", "category": "core", "equipment": ["Cabo", "Polia", "Elástico"]},
            194: {"pt": "Woodchopper no Cabo", "en": "Cable Woodchopper", "category": "core", "equipment": ["Cabo", "Polia"]},
            195: {"pt": "Slam com Bola Medicinal", "en": "Medicine Ball Slam", "category": "core", "equipment": ["Bola Medicinal"]},
            196: {"pt": "Abdominal Toque nos Pés", "en": "Toe Touch Crunch", "category": "core", "equipment": ["Peso Corporal"]},
            197: {"pt": "Abdominal Oblíquo", "en": "Side Crunch", "category": "core", "equipment": ["Peso Corporal"]},
            198: {"pt": "Abdominal Reverso", "en": "Reverse Crunch", "category": "core", "equipment": ["Peso Corporal"]},
            199: {"pt": "Elevação de Joelhos na Barra", "en": "Hanging Knee Raise", "category": "core", "equipment": ["Barra Fixa", "Peso Corporal"]},
            200: {"pt": "Prancha com Toque no Ombro", "en": "Plank Shoulder Taps", "category": "core", "equipment": ["Peso Corporal"]},
        }
        
        return exercises_data
    
    def get_filename(self, exercise_id, include_category=True, include_english=True):
        """Gera nome de arquivo organizado para o exercício"""
        if exercise_id not in self.exercises:
            return None
            
        exercise = self.exercises[exercise_id]
        
        # Formato: 001_categoria_nome-portugues_english-name
        filename_parts = []
        
        # ID com zero padding
        filename_parts.append(f"{exercise_id:03d}")
        
        # Categoria (opcional)
        if include_category:
            filename_parts.append(exercise['category'])
        
        # Nome em português (limpo)
        pt_name = self._clean_filename(exercise['pt'])
        filename_parts.append(pt_name)
        
        # Nome em inglês (opcional)
        if include_english:
            en_name = self._clean_filename(exercise['en'])
            filename_parts.append(en_name)
        
        return "_".join(filename_parts)
    
    def _clean_filename(self, name):
        """Limpa o nome para ser usado como nome de arquivo"""
        # Remove caracteres especiais e substitui espaços
        name = re.sub(r'[^\w\s-]', '', name)
        name = re.sub(r'\s+', '-', name.strip())
        return name.lower()
    
    def get_search_terms(self, exercise_id):
        """Retorna termos de busca para o exercício"""
        if exercise_id not in self.exercises:
            return None
            
        exercise = self.exercises[exercise_id]
        
        search_terms = [
            exercise['pt'],
            exercise['en'],
            f"{exercise['en']} exercise",
            f"{exercise['pt']} exercício",
            f"how to {exercise['en'].lower()}",
            f"como fazer {exercise['pt'].lower()}"
        ]
        
        # Adiciona termos com equipamentos
        for equipment in exercise['equipment'][:2]:  # Primeiros 2 equipamentos
            search_terms.append(f"{exercise['en']} {equipment}")
        
        return search_terms
    
    def export_mapping(self, filename="exercise_mapping.json"):
        """Exporta o mapeamento para JSON"""
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(self.exercises, f, ensure_ascii=False, indent=2)
    
    def get_category_exercises(self, category):
        """Retorna todos os exercícios de uma categoria"""
        return {k: v for k, v in self.exercises.items() if v['category'] == category}
    
    def list_all_filenames(self):
        """Lista todos os nomes de arquivos organizados"""
        filenames = {}
        for exercise_id in self.exercises:
            filename = self.get_filename(exercise_id)
            filenames[exercise_id] = filename
        return filenames

# Exemplo de uso
if __name__ == "__main__":
    mapper = ExerciseMapper()
    
    # Exemplos de nomes de arquivo
    print("Exemplos de nomes de arquivo:")
    for i in [1, 41, 71, 106, 136, 176]:
        filename = mapper.get_filename(i)
        print(f"Ex {i:03d}: {filename}")
    
    # Exporta mapeamento completo
    mapper.export_mapping()
    print("\nMapeamento exportado para exercise_mapping.json")