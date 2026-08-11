/**
 * @todo
 * this will be a page that will display a list of albums
 */

import Album from "../components/Album";
import { Container, Col, Row } from "react-bootstrap";
import {API} from "../constants";
import {useQuery } from "@tanstack/react-query";


function Home() {

  //From Lab
  const {isPending, error, data} = useQuery({
    queryKey: ['Data'], 
    queryFn: async () =>  {
    const response = await fetch(`${API}albums`)
    return await response.json()
  }

  })
  if (isPending) {
    return <h1> Loading...</h1>
  }

  if (error) {
    return 'An Error Has Occured: ' + error.message
  }
  

    return (
      <Container > 
        <Row >
          {data.map(data => (<Col className="p-3 d-flex"  md ={3}>  <Album img = {data.cover_image} title =  {data.title} description={data.description_short} price={data.price} artist={data.artist} release_year={data.release_year} id = {data.id}/> </Col> ))}
        </Row>
        </Container>
    )
  //https://getbootstrap.com/docs/4.0/utilities/flex/



}

export default Home;