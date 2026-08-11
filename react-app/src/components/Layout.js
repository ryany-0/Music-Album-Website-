import 'bootstrap/dist/css/bootstrap.min.css';
import { Navbar } from 'react-bootstrap';
import { Outlet } from 'react-router-dom';

function Main() {
    return (
        <div>
            <Navbar className="bg-secondary p-2">
                <Navbar.Brand> <a href="/" className="link-dark">My Music Maestro</a></Navbar.Brand>
            </Navbar>
                <Outlet />

        </div>
    );
}

export default Main;