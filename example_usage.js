/**
 * Exemplos de Uso do JSON Mockado de Exercícios
 *
 * Este arquivo demonstra várias formas de usar o JSON gerado
 * em aplicações JavaScript/TypeScript
 */

// ============================================
// 1. CARREGAR JSON EM NODE.JS / NEXT.JS
// ============================================

// Importação direta (formato ES6)
import exerciseData from './exercise_videos_mock.json';
// ou formato CommonJS
// const exerciseData = require('./exercise_videos_mock.json');

console.log(`Total de exercícios: ${exerciseData.total_exercises}`);
console.log(`Versão do dataset: ${exerciseData.version}`);

// ============================================
// 2. FILTRAR POR CATEGORIA
// ============================================

// Filtrar exercícios de pernas
const legExercises = exerciseData.exercises.filter(
  exercise => exercise.category === 'pernas'
);

console.log(`Exercícios de pernas: ${legExercises.length}`);

// Usar dados pré-agrupados por categoria
const chestExercises = exerciseData.exercises_by_category.peito;
console.log(`Exercícios de peito: ${chestExercises.length}`);

// ============================================
// 3. BUSCAR EXERCÍCIO POR ID
// ============================================

function getExerciseById(id) {
  return exerciseData.exercises.find(ex => ex.id === id);
}

const squat = getExerciseById(1);
console.log(`Exercício #1: ${squat.name.pt} (${squat.name.en})`);
console.log(`URL do vídeo 720p: ${squat.videos[0].url}`);

// ============================================
// 4. BUSCAR POR NOME
// ============================================

function searchExercises(searchTerm) {
  const term = searchTerm.toLowerCase();
  return exerciseData.exercises.filter(ex =>
    ex.name.pt.toLowerCase().includes(term) ||
    ex.name.en.toLowerCase().includes(term)
  );
}

const squatVariations = searchExercises('agachamento');
console.log(`Variações de agachamento encontradas: ${squatVariations.length}`);

// ============================================
// 5. FILTRAR POR EQUIPAMENTO
// ============================================

function getExercisesByEquipment(equipment) {
  return exerciseData.exercises.filter(ex =>
    ex.equipment.includes(equipment)
  );
}

const barbellExercises = getExercisesByEquipment('Barra');
const bodyweightExercises = getExercisesByEquipment('Peso Corporal');

console.log(`Exercícios com barra: ${barbellExercises.length}`);
console.log(`Exercícios com peso corporal: ${bodyweightExercises.length}`);

// ============================================
// 6. COMPONENTE REACT - LISTA DE EXERCÍCIOS
// ============================================

/*
import React from 'react';
import exerciseData from './exercise_videos_mock.json';

function ExerciseList({ category }) {
  const exercises = category
    ? exerciseData.exercises.filter(ex => ex.category === category)
    : exerciseData.exercises;

  return (
    <div className="exercise-list">
      <h2>Exercícios ({exercises.length})</h2>
      <div className="grid">
        {exercises.map(exercise => (
          <ExerciseCard key={exercise.id} exercise={exercise} />
        ))}
      </div>
    </div>
  );
}

function ExerciseCard({ exercise }) {
  return (
    <div className="exercise-card">
      <img
        src={exercise.thumbnail}
        alt={exercise.name.pt}
        className="thumbnail"
      />
      <h3>{exercise.name.pt}</h3>
      <p className="english-name">{exercise.name.en}</p>
      <div className="equipment">
        {exercise.equipment.map((eq, i) => (
          <span key={i} className="badge">{eq}</span>
        ))}
      </div>
      <video
        src={exercise.videos[0].url}
        poster={exercise.thumbnail}
        controls
        className="video-player"
      />
    </div>
  );
}

export default ExerciseList;
*/

// ============================================
// 7. COMPONENTE REACT - PLAYER DE VÍDEO
// ============================================

/*
import React, { useState } from 'react';

function ExerciseVideoPlayer({ exerciseId }) {
  const exercise = exerciseData.exercises.find(ex => ex.id === exerciseId);
  const [currentQuality, setCurrentQuality] = useState(0);

  if (!exercise) return <div>Exercício não encontrado</div>;

  const currentVideo = exercise.videos[currentQuality];

  return (
    <div className="video-player">
      <h2>{exercise.name.pt}</h2>
      <h3>{exercise.name.en}</h3>

      <video
        key={currentVideo.url}
        src={currentVideo.url}
        poster={exercise.thumbnail}
        controls
        autoPlay
      />

      <div className="quality-selector">
        {exercise.videos.map((video, index) => (
          <button
            key={index}
            onClick={() => setCurrentQuality(index)}
            className={currentQuality === index ? 'active' : ''}
          >
            {video.quality} ({video.size_mb}MB)
          </button>
        ))}
      </div>

      <div className="metadata">
        <p>Duração: {currentVideo.duration}s</p>
        <p>Categoria: {exercise.category}</p>
        <p>Equipamentos: {exercise.equipment.join(', ')}</p>
      </div>
    </div>
  );
}
*/

// ============================================
// 8. HOOK CUSTOMIZADO REACT
// ============================================

/*
import { useMemo } from 'react';
import exerciseData from './exercise_videos_mock.json';

function useExercises(filters = {}) {
  const exercises = useMemo(() => {
    let result = exerciseData.exercises;

    if (filters.category) {
      result = result.filter(ex => ex.category === filters.category);
    }

    if (filters.equipment) {
      result = result.filter(ex =>
        ex.equipment.includes(filters.equipment)
      );
    }

    if (filters.search) {
      const term = filters.search.toLowerCase();
      result = result.filter(ex =>
        ex.name.pt.toLowerCase().includes(term) ||
        ex.name.en.toLowerCase().includes(term)
      );
    }

    return result;
  }, [filters]);

  return exercises;
}

// Uso do hook:
function MyComponent() {
  const legExercises = useExercises({ category: 'pernas' });
  const barbellExercises = useExercises({ equipment: 'Barra' });

  return <div>...</div>;
}
*/

// ============================================
// 9. API REST SIMULADA (MOCK)
// ============================================

class MockExerciseAPI {
  constructor() {
    this.data = exerciseData;
  }

  // GET /exercises
  getAllExercises() {
    return Promise.resolve({
      data: this.data.exercises,
      total: this.data.total_exercises,
      stats: this.data.stats
    });
  }

  // GET /exercises/:id
  getExerciseById(id) {
    const exercise = this.data.exercises.find(ex => ex.id === parseInt(id));
    return exercise
      ? Promise.resolve({ data: exercise })
      : Promise.reject({ error: 'Exercise not found', status: 404 });
  }

  // GET /exercises/category/:category
  getExercisesByCategory(category) {
    const exercises = this.data.exercises_by_category[category];
    return exercises
      ? Promise.resolve({ data: exercises })
      : Promise.reject({ error: 'Category not found', status: 404 });
  }

  // GET /exercises/search?q=termo
  searchExercises(query) {
    const term = query.toLowerCase();
    const results = this.data.exercises.filter(ex =>
      ex.name.pt.toLowerCase().includes(term) ||
      ex.name.en.toLowerCase().includes(term)
    );
    return Promise.resolve({ data: results, total: results.length });
  }

  // GET /categories
  getCategories() {
    return Promise.resolve({ data: this.data.categories });
  }

  // GET /stats
  getStats() {
    return Promise.resolve({ data: this.data.stats });
  }
}

// Uso da API mockada
const api = new MockExerciseAPI();

api.getAllExercises()
  .then(response => console.log('Todos exercícios:', response.data.length));

api.getExerciseById(1)
  .then(response => console.log('Agachamento:', response.data.name.pt));

api.searchExercises('supino')
  .then(response => console.log('Resultados de supino:', response.total));

// ============================================
// 10. TYPESCRIPT TYPES (OPCIONAL)
// ============================================

/*
export interface Exercise {
  id: number;
  name: {
    pt: string;
    en: string;
  };
  category: string;
  equipment: string[];
  videos: Video[];
  thumbnail: string;
  metadata: {
    filename: string;
    folder: string;
    search_terms: string[];
  };
}

export interface Video {
  variant: number;
  url: string;
  quality: string;
  duration: number;
  size_mb: number;
  format: string;
}

export interface ExerciseData {
  version: string;
  generated_at: string;
  total_exercises: number;
  categories: Record<string, { name: string; folder: string }>;
  exercises: Exercise[];
  exercises_by_category: Record<string, Exercise[]>;
  stats: {
    total_exercises: number;
    by_category: Record<string, number>;
    total_video_variants: number;
    total_mock_size_mb: number;
  };
}
*/

// ============================================
// 11. CARREGAR JSON VIA FETCH (BROWSER)
// ============================================

/*
async function loadExercises() {
  try {
    const response = await fetch('/exercise_videos_mock.json');
    const data = await response.json();

    console.log('Exercícios carregados:', data.total_exercises);
    return data;
  } catch (error) {
    console.error('Erro ao carregar exercícios:', error);
    throw error;
  }
}

// Uso
loadExercises().then(data => {
  // Usar os dados
  const exercises = data.exercises;
  // ...
});
*/

// ============================================
// 12. ESTATÍSTICAS E ANÁLISES
// ============================================

function analyzeExercises() {
  const stats = {
    totalExercises: exerciseData.total_exercises,
    byCategory: exerciseData.stats.by_category,
    equipmentUsage: {},
    avgVideoSize: 0,
    totalVideoSize: exerciseData.stats.total_mock_size_mb
  };

  // Contar uso de equipamentos
  exerciseData.exercises.forEach(ex => {
    ex.equipment.forEach(eq => {
      stats.equipmentUsage[eq] = (stats.equipmentUsage[eq] || 0) + 1;
    });
  });

  // Calcular tamanho médio de vídeo
  const totalVideos = exerciseData.exercises.reduce(
    (sum, ex) => sum + ex.videos.length, 0
  );
  stats.avgVideoSize = stats.totalVideoSize / totalVideos;

  return stats;
}

const stats = analyzeExercises();
console.log('Estatísticas:', stats);
console.log('Equipamento mais usado:',
  Object.entries(stats.equipmentUsage)
    .sort((a, b) => b[1] - a[1])[0]
);
