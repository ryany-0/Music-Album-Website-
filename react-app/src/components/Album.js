import {Card} from "react-bootstrap";

function Albums({title, artist, price, release_year, description, img ,id}) {
   
    return (
     <Card>
        <Card.Body>
            <img src ={img}  width="250px" height="250px"/>
            <Card.Link href={`/albums/${id}`}><Card.Title>{title}</Card.Title></Card.Link>
            <Card.Text className="fw-bold">£{price}</Card.Text>
            <Card.Text>{artist} ({release_year})</Card.Text>
            <Card.Text className="text-secondary">{description}</Card.Text>
            
        </Card.Body>
     </Card>
    );
}

export default Albums;