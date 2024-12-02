// src/App.js
import React from 'react';
import './App.css';
import AlbumList from './componenets/Home';
import AlbumDetails from './componenets/Album';
import { Route, Routes } from 'react-router-dom';

function App() {
    return (
        <div className="App">
            <header className="App-header">
                <h1>Maestro</h1>
            </header>
            <Routes>
                <Route path="/" element={<AlbumList />} />
                <Route path="/album/:id" element={<AlbumDetails />} />
            </Routes>
        </div>
    );
}

export default App;
