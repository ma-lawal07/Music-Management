// src/api/api.js
const BASE_URL = 'http://localhost:8000/api';

export const fetchAlbums = async () => {
    const response = await fetch(`${BASE_URL}/albums/`);
    if (!response.ok) {
        throw new Error('Failed to fetch albums');
    }
    return response.json();
};

export const fetchAlbumDetails = async (id) => {
    const response = await fetch(`${BASE_URL}/albums/${id}/`);
    if (!response.ok) {
        throw new Error(`Failed to fetch album with id ${id}`);
    }
    return response.json();
};
