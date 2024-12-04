/**
 * @todo
 * this will be a page that will display a list of albums
 */

import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { fetchAlbums } from '../api/Api';
import 'bootstrap/dist/css/bootstrap.min.css'; // Import Bootstrap CSS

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
        return <div className="alert alert-danger">Error: {error}</div>;
    }

    return (
        <div className="container mt-5">
            <h1 className="my-4">Albums</h1>
            <div className="row">
                {albums.map(album => (
                    <div key={album.id} className="col-md-4 mb-4">
                        <div className="card h-100">
                            <img src={album.cover_image} className="card-img-top" alt={`${album.title} cover`} />
                            <div className="card-body text-center">
                                <Link to={`/Album/${album.id}`} className="card-title h5 text-primary">{album.title}</Link>
                                <div className="card-text text-muted">by {album.artist}</div>
                                <div className="d-flex justify-content-between mt-3">
                                    <div className="text-dark font-weight-bold">£{album.price}</div>
                                    <div className="text-secondary">{album.release_date.split('-')[0]}</div>
                                </div>
                            </div>
                        </div>
                    </div>
                ))}
            </div>
        </div>
    );
};

export default AlbumList;
