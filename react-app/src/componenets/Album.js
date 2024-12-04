/**
 * @todo
 * this will be a page that will display a single album
 */

import React, { useEffect, useState } from 'react';
import { useParams, Link } from 'react-router-dom';
import { fetchAlbumDetails } from '../api/Api';
import 'bootstrap/dist/css/bootstrap.min.css'; // Import Bootstrap CSS
//import './Album.css'; // Import your custom CSS file for additional styling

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
        return <div className="alert alert-danger">Error: {error}</div>;
    }

    if (!album) {
        return <div>Loading...</div>;
    }

    return (
        <div>
            <header className="bg-dark text-white text-center py-3">
                <h1>Album Details</h1>
            </header>
            <div className="container mt-4">
                <Link to="/" className="btn btn-secondary mb-3">Back to Album List</Link>
                <div className="row mb-4">
                    <div className="col-md-4">
                        <img src={album.cover_image} alt={`${album.title} cover`} className="img-fluid rounded" />
                    </div>
                    <div className="col-md-8">
                        <h1>{album.title} <small className="text-muted">(Deluxe Edition)</small></h1>
                        <p className="h4 text-primary">£{album.price}</p>
                        <p className="text-muted">
                            {album.artist} ({album.release_date.split('-')[0]}),
                            {album.tracks.length} Songs, {album.total_duration}
                        </p>
                        <p>{album.description}</p>
                    </div>
                </div>
                <div className="mt-4">
                    <h4>Tracklist</h4>
                    <ul className="list-group">
                        {album.tracks.map((track, index) => (
                            <li key={index} className="list-group-item">
                                {index + 1}. {track.title}
                            </li>
                        ))}
                    </ul>
                </div>
            </div>
        </div>
    );
};

export default AlbumDetails;
