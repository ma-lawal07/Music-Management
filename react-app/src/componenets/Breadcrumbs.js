// src/components/Breadcrumbs.js
import React from 'react';
import { Link, useLocation } from 'react-router-dom';
import './Breadcrumbs.css';

const Breadcrumbs = () => {
    const location = useLocation();
    const paths = location.pathname.split('/').filter(Boolean);

    return (
        <div className="breadcrumbs">
            <Link to="/">Albums</Link>
            {paths.map((path, index) => (
                <React.Fragment key={index}>
                    <span className="separator">/</span>
                    <Link to={`/${paths.slice(0, index + 1).join('/')}`}>
                        {decodeURIComponent(path)}
                    </Link>
                </React.Fragment>
            ))}
        </div>
    );
};

export default Breadcrumbs;
