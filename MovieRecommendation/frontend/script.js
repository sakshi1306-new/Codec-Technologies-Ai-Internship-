const API_BASE_URL = 'http://127.0.0.1:5000';

document.addEventListener('DOMContentLoaded', () => {
    fetchMovies();

    document.getElementById('btn-content-recommend').addEventListener('click', getContentRecommendations);
    document.getElementById('btn-collab-recommend').addEventListener('click', getCollaborativeRecommendations);
});

async function fetchMovies() {
    try {
        const response = await fetch(`${API_BASE_URL}/movies`);
        const movies = await response.json();
        const select = document.getElementById('movie-select');

        movies.forEach(movie => {
            const option = document.createElement('option');
            option.value = movie.title;
            option.textContent = movie.title;
            select.appendChild(option);
        });
    } catch (error) {
        console.error('Error fetching movies:', error);
    }
}

async function getContentRecommendations() {
    const movieTitle = document.getElementById('movie-select').value;
    if (!movieTitle) {
        showError('Please select a movie first.');
        return;
    }

    // Update UI Title
    document.getElementById('results-title').textContent = `Because you watched "${movieTitle}"`;

    fetchRecommendations(`${API_BASE_URL}/recommend/content?title=${encodeURIComponent(movieTitle)}`);
}

async function getCollaborativeRecommendations() {
    const userId = document.getElementById('user-id').value;
    if (!userId) {
        showError('Please enter a User ID.');
        return;
    }

    // Update UI Title
    document.getElementById('results-title').textContent = `Top Picks for User ${userId}`;

    fetchRecommendations(`${API_BASE_URL}/recommend/collaborative?user_id=${userId}`);
}

async function fetchRecommendations(url) {
    const resultsSection = document.getElementById('results-section');
    const container = document.getElementById('recommendations-container');
    const loading = document.getElementById('loading');
    const errorMsg = document.getElementById('error-message');
    const noResults = document.getElementById('no-results');

    // Reset UI
    resultsSection.classList.remove('hidden');
    container.innerHTML = '';
    errorMsg.classList.add('hidden');
    noResults.classList.add('hidden');
    loading.classList.remove('hidden');

    // Scroll to results
    resultsSection.scrollIntoView({ behavior: 'smooth', block: 'start' });

    try {
        const response = await fetch(url);
        const data = await response.json();

        loading.classList.add('hidden');

        if (response.ok) {
            if (data.recommendations && data.recommendations.length > 0) {
                displayRecommendations(data.recommendations);
            } else {
                noResults.classList.remove('hidden');
            }
        } else {
            showError(data.error || 'Failed to fetch recommendations.');
        }
    } catch (error) {
        loading.classList.add('hidden');
        showError('Network error. Is the backend running?');
    }
}

function displayRecommendations(movies) {
    const container = document.getElementById('recommendations-container');

    movies.forEach(movie => {
        const card = document.createElement('div');
        card.className = 'movie-card';

        // Format genres: replace | with " • "
        const genreText = movie.genres ? movie.genres.replace(/\|/g, ' • ') : 'Unknown Genre';

        // Use poster from API or fallback
        const posterUrl = movie.poster_url || 'https://via.placeholder.com/300x450.png?text=No+Poster';

        // Language Badge logic
        const language = movie.language || 'English';
        const badgeClass = language === 'Hindi' ? 'badge-bollywood' : 'badge-hollywood';
        const badgeText = language === 'Hindi' ? 'Bollywood' : 'Hollywood';

        card.innerHTML = `
            <div class="poster-container">
                <span class="language-badge ${badgeClass}">${badgeText}</span>
                <img src="${posterUrl}" 
                     alt="${movie.title}" 
                     class="poster-image" 
                     loading="lazy"
                     onerror="this.onerror=null; this.src='https://via.placeholder.com/300x450.png?text=No+Image';">
            </div>
            <div class="card-content">
                <h3>${movie.title}</h3>
                <div class="movie-genres">${genreText}</div>
            </div>
        `;
        container.appendChild(card);
    });
}

function showError(message) {
    const errorMsg = document.getElementById('error-message');
    errorMsg.textContent = message;
    errorMsg.classList.remove('hidden');
}
