use crawlora_letterboxd::{Client, LetterboxdSearchParams, ModelLetterboxdSearchResponseDoc};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .letterboxd
        .search(LetterboxdSearchParams {
            q: Some("Spirited Away".to_owned()),
            limit: Some(3),
            ..Default::default()
        })
        .await?;
    let data: ModelLetterboxdSearchResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
