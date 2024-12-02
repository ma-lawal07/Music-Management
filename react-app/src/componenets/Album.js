/**
 * @todo
 * this will be a page that will display a single album
 */

// src/components/AlbumDetails.js
import React, { useEffect, useState } from 'react';
import { useParams} from 'react-router-dom';
import { fetchAlbumDetails } from '../api/Api';
import Breadcrumbs from './Breadcrumbs';
import './Album.css';

const AlbumDetails = () => {
    const { id } = useParams();
    const [album, setAlbum] = useState(null);
    const [error, setError] = useState(null);

    useEffect(() => {
        const loadAlbumDetails = async () => {
            try {
                const data = await fetchAlbumDetails(id);
                setAlbum(data);
            } catch (error) {
                setError(error.message);
            }
        };

        loadAlbumDetails();
    }, [id]);

    if (error) {
        return <div className="error">Error: {error}</div>;
    }

    if (!album) {
        return <div>Loading...</div>;
    }

    return (
      <div>
        <header>
           <Breadcrumbs></Breadcrumbs>
        </header>
        <div className="container">
          <div className="album-details">
            <img src={album.cover_image} alt={`${album.title} cover`} />
            <div className="album-info">
              <h1>{album.title} (Deluxe Edition)</h1>
              <p className="price">£{album.price}</p>
              <p className="artist">{album.artist} ({album.release_date.split('-')[0]}), {album.tracks.length} Songs, {album.total_duration}</p>
              <p className="description">{album.description}</p>
            </div>
          </div>
          <div className="options">
            {album.tracks.map((track, index) => (
              <p key={index}>{index + 1}. {track.title}</p>
            ))}
          </div>
        </div>
      </div>
    );
};

export default AlbumDetails;

