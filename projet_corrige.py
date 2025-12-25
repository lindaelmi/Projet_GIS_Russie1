#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
PROJET FINAL - Analyse des espaces verts du District Fédéral Central de la Russie
ФИНАЛЬНЫЙ ПРОЕКТ - Анализ зеленых насаждений Центрального федерального округа России
"""

print("="*60)
print("PROJET UNIVERSITAIRE - ANALYSE GIS / УНИВЕРСИТЕТСКИЙ ПРОЕКТ - ГИС АНАЛИЗ")
print("="*60)

import os
import sys
import geopandas as gpd
import matplotlib.pyplot as plt
from datetime import datetime

# ============================================================================
# CONFIGURATION DES DOSSIERS / НАСТРОЙКА ПАПОК
# ============================================================================
BASE_DIR = r"C:\Projet_GIS_Russie"  # Dossier principal проекта / Основная папка проекта
DATA_DIR = os.path.join(BASE_DIR, "01_Donnees_Extraites")  # Données sources / Исходные данные
RESULTS_DIR = os.path.join(BASE_DIR, "03_Resultats")  # Résultats / Результаты

print(f"\n[1] Dossier données: {DATA_DIR}")
print(f"[1] Папка с данными: {DATA_DIR}")

# ============================================================================
# CHARGEMENT DES DONNÉES / ЗАГРУЗКА ДАННЫХ
# ============================================================================
shp_file = os.path.join(DATA_DIR, "gis_osm_landuse_a_free_1.shp")
gdf = gpd.read_file(shp_file)  # Lecture du fichier shapefile / Чтение shapefile-файла
print(f"[2] Données chargées: {len(gdf):,} entités")
print(f"[2] Данные загружены: {len(gdf):,} объектов")

# ============================================================================
# FILTRAGE DES ESPACES VERTS / ФИЛЬТРАЦИЯ ЗЕЛЕНЫХ ЗОН
# ============================================================================
# Dictionnaire des types d'espaces verts / Словарь типов зеленых насаждений
ESPACES_VERTS = {
    'park': ('Parc', 'Парк'),
    'forest': ('Forêt', 'Лес'),
    'grass': ('Pelouse', 'Газон'),
    'meadow': ('Prairie', 'Луг'),
    'orchard': ('Verger', 'Фруктовый сад'),
    'vineyard': ('Vignoble', 'Виноградник'),
    'nature_reserve': ('Réserve', 'Заповедник'),
    'recreation_ground': ('Terrain loisirs', 'Зона отдыха')
}

# Filtrage des données / Фильтрация данных
gdf_verts = gdf[gdf['fclass'].isin(ESPACES_VERTS.keys())].copy()
print(f"[3] Espaces verts identifiés: {len(gdf_verts):,}")
print(f"[3] Выявлено зеленых зон: {len(gdf_verts):,}")

# ============================================================================
# STATISTIQUES / СТАТИСТИКА
# ============================================================================
stats = gdf_verts['fclass'].value_counts()  # Comptage par catégorie / Подсчет по категориям
print("\n📊 RÉPARTITION / РАСПРЕДЕЛЕНИЕ:")
print("-"*50)

for type_en, count in stats.items():
    type_fr, type_ru = ESPACES_VERTS.get(type_en, (type_en, type_en))
    pct = (count/len(gdf_verts))*100
    print(f"  {type_fr:20} / {type_ru:20}: {count:8,} ({pct:.1f}%)")

# ============================================================================
# CRÉATION DU DOSSIER DE RÉSULTATS / СОЗДАНИЕ ПАПКИ РЕЗУЛЬТАТОВ
# ============================================================================
os.makedirs(RESULTS_DIR, exist_ok=True)  # Crée le dossier si inexistant / Создает папку если не существует
print(f"\n[4] Dossier résultats créé: {RESULTS_DIR}")
print(f"[4] Папка результатов создана: {RESULTS_DIR}")

# ============================================================================
# CRÉATION DE LA CARTE / СОЗДАНИЕ КАРТЫ
# ============================================================================
print("\n[5] Création de la carte... / Создание карты...")

try:
    plt.figure(figsize=(10, 8))
    # Échantillonnage pour éviter la surcharge / Выборка для избежания перегрузки
    if len(gdf_verts) > 5000:
        echantillon = gdf_verts.sample(n=5000, random_state=42)  # Échantillon aléatoire / Случайная выборка
        print("  Échantillon de 5,000 entités sélectionné")
        print("  Выбрана выборка из 5,000 объектов")
    else:
        echantillon = gdf_verts
        print("  Toutes les entités utilisées")
        print("  Использованы все объекты")
    
    # Visualisation / Визуализация
    echantillon.plot(color='green', alpha=0.5, edgecolor='darkgreen', linewidth=0.3)
    
    # Titre bilingue / Двуязычный заголовок
    plt.title("Espaces verts - District Fédéral Central\nЗеленые зоны - Центральный федеральный округ\n(Échantillon de 5,000 entités / Выборка из 5,000 объектов)")
    
    # Sauvegarde / Сохранение
    carte_path = os.path.join(RESULTS_DIR, "carte_espaces_verts.png")
    plt.savefig(carte_path, dpi=150, bbox_inches='tight')
    plt.close()  # Ferme la figure pour libérer la mémoire / Закрывает график для освобождения памяти
    
    print(f"✅ Carte générée: {carte_path}")
    print(f"✅ Карта создана: {carte_path}")
    
except Exception as e:
    print(f"⚠️ Erreur lors de la création de la carte: {str(e)}")
    print(f"⚠️ Ошибка при создании карты: {str(e)}")
    carte_path = "non_générée"

# ============================================================================
# GÉNÉRATION DU RAPPORT / ГЕНЕРАЦИЯ ОТЧЕТА
# ============================================================================
print("\n[6] Génération du rapport... / Генерация отчета...")
rapport_path = os.path.join(RESULTS_DIR, "rapport_final.txt")

with open(rapport_path, 'w', encoding='utf-8') as f:
    # En-tête du rapport / Заголовок отчета
    f.write("="*60 + "\n")
    f.write("RAPPORT D'ANALYSE GÉOSPATIALE\n")
    f.write("ОТЧЕТ ГЕОПРОСТРАНСТВЕННОГО АНАЛИЗА\n")
    f.write("="*60 + "\n\n")
    
    # Informations générales / Общая информация
    f.write(f"Date / Дата: {datetime.now().strftime('%d/%m/%Y %H:%M')}\n")
    f.write(f"Fichier / Файл: gis_osm_landuse_a_free_1.shp\n")
    f.write(f"Total entités / Всего объектов: {len(gdf):,}\n")
    f.write(f"Espaces verts / Зеленые зоны: {len(gdf_verts):,}\n")
    
    # Statistiques détaillées / Детальная статистика
    f.write("\n" + "-"*60 + "\n")
    f.write("RÉPARTITION PAR TYPE / РАСПРЕДЕЛЕНИЕ ПО ТИПАМ:\n")
    f.write("-"*60 + "\n")
    
    for type_en, count in stats.items():
        type_fr, type_ru = ESPACES_VERTS.get(type_en, (type_en, type_en))
        pct = (count/len(gdf_verts))*100
        f.write(f"{type_fr:20} / {type_ru:20}: {count:8,} ({pct:.1f}%)\n")
    
    # Méthodologie / Методология
    f.write("\n" + "-"*60 + "\n")
    f.write("MÉTHODOLOGIE / МЕТОДОЛОГИЯ:\n")
    f.write("-"*60 + "\n")
    f.write("• Source / Источник: OpenStreetMap / Geofabrik\n")
    f.write("• Outils / Инструменты: GeoPandas, Python, Matplotlib\n")
    f.write("• Zone d'étude / Район исследования: District Fédéral Central de Russie\n")
    f.write("  Центральный федеральный округ России\n")
    f.write("• Projection / Проекция: WGS84 (EPSG:4326)\n")
    f.write("• Données / Данные: Couche 'landuse' d'OpenStreetMap\n")
    f.write("  Слой 'landuse' из OpenStreetMap\n")
    
    # Informations techniques / Техническая информация
    f.write("\n" + "-"*60 + "\n")
    f.write("INFORMATIONS TECHNIQUES / ТЕХНИЧЕСКАЯ ИНФОРМАЦИЯ:\n")
    f.write("-"*60 + "\n")
    f.write(f"• Système / Система: {sys.platform}\n")
    f.write(f"• Version Python / Версия Python: {sys.version[:6]}\n")
    f.write(f"• Chemin données / Путь к данным: {DATA_DIR}\n")
    f.write(f"• Chepsultats / Путь к результатам: {RESULTS_DIR}\n")

print(f"✅ Rapport généré: {rapport_path}")
print(f"✅ Отчет создан: {rapport_path}")

# ============================================================================
# CONCLUSION / ЗАКЛЮЧЕНИЕ
# ============================================================================
print("\n" + "="*60)
print("✅ PROJET RÉUSSI ! / ПРОЕКТ УСПЕШНО ЗАВЕРШЕН!")
print("="*60)

print(f"\n📊 RÉSULTATS FINAUX / ИТОГОВЫЕ РЕЗУЛЬТАТЫ:")
print(f"• {len(gdf_verts):,} espaces verts analysés / зеленых зон проанализировано")
print(f"• {len(ESPACES_VERTS)} catégories identifiées / категорий выявлено")

# Trouver la catégorie principale / Найти основную категорию
if not stats.empty:
    principale_categorie = stats.index[0]
    type_fr, type_ru = ESPACES_VERTS.get(principale_categorie, (principale_categorie, principale_categorie))
    count = stats.iloc[0]
    print(f"• Principale catégorie / Основная категория: {type_fr} ({type_ru}) - {count:,} entités / объектов")

print(f"\n📁 DOSSIER RÉSULTATS / ПАПКА РЕЗУЛЬТАТОВ:")
print(f"  {RESULTS_DIR}")

print("\n🎯 PRÊT POUR LA PRÉSENTATION ! / ГОТОВО К ПРЕЗЕНТАЦИИ!")
print("\n" + "="*60)