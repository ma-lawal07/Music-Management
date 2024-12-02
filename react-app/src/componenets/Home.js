/**
 * @todo
 * this will be a page that will display a list of albums
 */

// src/api/api.js

// src/components/AlbumList.js
import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { fetchAlbums } from '../api/Api';
import './AlbumList.css'; // Import your CSS file

const AlbumList = () => {
    const [albums, setAlbums] = useState([]);
    const [error, setError] = useState(null);

    useEffect(() => {
        const loadAlbums = async () => {
            try {
                const data = await fetchAlbums();
                setAlbums(data);
            } catch (error) {
                setError(error.message);
            }
        };

        loadAlbums();
    }, []);

    if (error) {
        return <div className="error">Error: {error}</div>;
    }

    return (
        <div>
            <h1>Albums</h1>
            <ul className="album-list">
                {albums.map(album => (
                    <li key={album.id} className="album-info">
                        <img src={album.cover_image} alt={`${album.title} cover`} />
                        <div className="album-details">
                            <Link to={`/Album/${album.id}`} className="title">{album.title}</Link>
                            <div className="artist">by {album.artist}</div>
                            <div className="additional-info">
                                <div className="price">£{album.price}</div>
                                <div className="year">{album.release_date.split('-')[0]}</div>
                            </div>
                        </div>
                    </li>
                ))}
            </ul>
        </div>
    );
};

export default AlbumList;
