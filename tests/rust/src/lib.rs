#[cfg(test)]
mod tests {
    use faqieh::apis::{
        channels_api::*, configuration, media_api::*, playlists_api::*, search_api::*,
        speakers_api::*, transcripts_api::*, Error,
    };
    const BIG: i64 = 9007199254740993;

    #[tokio::test]
    async fn public_api() {
        let config = configuration::Configuration {
            base_path: std::env::var("FAQIEH_TEST_URL").unwrap(),
            ..Default::default()
        };
        let params = ListSpeakersParams {
            q: None,
            page: None,
            per_page: None,
            fields: None,
            embed: None,
            locale: None,
            include_empty: None,
        };
        let first = list_speakers(&config, params.clone()).await.unwrap();
        assert_eq!(first.data[0].id, BIG);
        assert_eq!(first.data[0].name.as_deref(), Some("العلم"));
        assert_eq!(first.data[0].bio, Some(None));
        let second = list_speakers(
            &config,
            ListSpeakersParams {
                page: first.pagination.next_page.flatten(),
                ..params
            },
        )
        .await
        .unwrap();
        assert_eq!(second.data[0].id, BIG + 1);
        assert_eq!(second.pagination.next_page, Some(None));
        assert_eq!(
            get_speaker(
                &config,
                GetSpeakerParams {
                    id: BIG,
                    fields: None,
                    embed: None,
                    locale: None
                }
            )
            .await
            .unwrap()
            .data
            .id,
            BIG
        );
        assert_eq!(
            list_channels(
                &config,
                ListChannelsParams {
                    q: None,
                    page: None,
                    per_page: None,
                    fields: None,
                    embed: None,
                    locale: None,
                    include_empty: None
                }
            )
            .await
            .unwrap()
            .data[0]
                .id,
            BIG
        );
        assert_eq!(
            get_channel(
                &config,
                GetChannelParams {
                    id: BIG,
                    fields: None,
                    embed: None,
                    locale: None
                }
            )
            .await
            .unwrap()
            .data
            .id,
            BIG
        );
        assert_eq!(
            list_playlists(
                &config,
                ListPlaylistsParams {
                    q: None,
                    page: None,
                    per_page: None,
                    fields: None,
                    embed: None,
                    locale: None,
                    include_empty: None,
                    speaker_id: None,
                    channel_id: None
                }
            )
            .await
            .unwrap()
            .data[0]
                .id,
            BIG
        );
        assert_eq!(
            get_playlist(
                &config,
                GetPlaylistParams {
                    id: BIG,
                    fields: None,
                    embed: None,
                    locale: None
                }
            )
            .await
            .unwrap()
            .data
            .id,
            BIG
        );
        assert_eq!(
            list_media(
                &config,
                ListMediaParams {
                    q: None,
                    page: None,
                    per_page: None,
                    fields: None,
                    embed: None,
                    locale: None,
                    speaker_id: None,
                    channel_id: None,
                    playlist_id: None
                }
            )
            .await
            .unwrap()
            .data[0]
                .id,
            BIG
        );
        assert_eq!(
            get_medium(
                &config,
                GetMediumParams {
                    id: BIG,
                    fields: None,
                    embed: None,
                    locale: None
                }
            )
            .await
            .unwrap()
            .data
            .id,
            BIG
        );
        for status in [404, 429] {
            match get_speaker(
                &config,
                GetSpeakerParams {
                    id: status,
                    fields: None,
                    embed: None,
                    locale: None,
                },
            )
            .await
            {
                Err(Error::ResponseError(response)) => {
                    assert_eq!(response.status.as_u16(), status as u16)
                }
                result => panic!("HTTP error ignored: {:?}", result),
            }
        }
        search(
            &config,
            SearchParams {
                q: "العلم".into(),
                types: None,
                page: None,
                speaker_ids_left_square_bracket_right_square_bracket: Some(vec![42, 43]),
                channel_ids_left_square_bracket_right_square_bracket: None,
                playlist_ids_left_square_bracket_right_square_bracket: None,
                published_from: Some("2026-01-02".parse().unwrap()),
                published_to: None,
                duration_min: None,
                duration_max: None,
                facets: None,
                locale: None,
            },
        )
        .await
        .unwrap();
        assert_eq!(
            list_transcripts(
                &config,
                ListTranscriptsParams {
                    medium_id: 42,
                    locale: None
                }
            )
            .await
            .unwrap()
            .data[0]
                .language,
            "ar"
        );
        let params = GetTranscriptParams {
            medium_id: 42,
            language: "ar".into(),
            q: None,
            page: None,
            per_page: None,
            fields: None,
            full: None,
        };
        let transcript = get_transcript(&config, params.clone()).await.unwrap();
        assert_eq!(transcript.data.segments[0].id, BIG);
        assert_eq!(transcript.data.segments[0].start_time, Some(1.5));
        let next = get_transcript(
            &config,
            GetTranscriptParams {
                page: transcript.pagination.unwrap().next_page.flatten(),
                ..params
            },
        )
        .await
        .unwrap();
        assert_eq!(next.data.segments[0].id, BIG + 1);
        assert_eq!(next.pagination.unwrap().next_page, Some(None));
        for format in ["txt", "srt", "pdf"] {
            let response = download_transcript(
                &config,
                DownloadTranscriptParams {
                    medium_id: 42,
                    language: "ar".into(),
                    format: format.into(),
                },
            )
            .await
            .unwrap();
            assert_eq!(response.status().as_u16(), 200);
            let bytes = response.bytes().await.unwrap();
            let expected: &[u8] = if format == "pdf" {
                b"%PDF-1.7\n\x80\xff\x00\n%%EOF\n"
            } else {
                "العلم\n".as_bytes()
            };
            assert_eq!(bytes.as_ref(), expected);
        }
        let pending = download_transcript(
            &config,
            DownloadTranscriptParams {
                medium_id: 202,
                language: "ar".into(),
                format: "pdf".into(),
            },
        )
        .await
        .unwrap();
        assert_eq!(pending.status().as_u16(), 202);
        assert!(pending.text().await.unwrap().contains("preparing"));
    }
}
