/**
 * @todo
 * this will be a page that will display a single album
 */

import {useParams} from "react-router-dom";
import { Container, Row, Col } from "react-bootstrap";
import { API } from "../constants";
import { useQuery } from "@tanstack/react-query";

function Album() {

    const {id} = useParams();
    //From Lab
    const { isPending, error, data } = useQuery({
        queryKey: ['AlbumData'],
        queryFn: async () => {
            const response = await fetch(`${API}albums/${id}`)
            return await response.json()
        }

    })


    if (isPending) {
        return <h1> Loading...</h1>
    }

    if (error) {
        return 'An Error Has Occured: ' + error.message
    }

    console.log(data.tracks)



    return (
        <div>
            <h4 className="p-2 text-secondary"> <a href='/'>Albums</a>/{data.title} </h4>
        <Container>
            <div md={3}>
                    <Row>
                       <Col> <img src  = {data.cover_image} width="100%" height="100%"/></Col> 
                       <Col md={8}> <h1> {data.title} </h1> 
                       <p>£{data.price} </p>
                       <p>{data.artist}, ({data.release_year}),  {data.tracks.length} Songs,  {Math.floor(data.total_playtime / 60) } min {data.total_playtime % 60} secs </p>
                       <p className="text-secondary"> {data.description}</p>
                       </Col>
                    </Row>
            </div>
            <ol className="mt-5">
             {data.tracks.map(data => (  <li>{data.title}</li>))} 
            </ol>
        </Container>
        </div>
    )
}
export default Album; 