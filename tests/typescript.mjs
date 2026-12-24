import assert from 'node:assert/strict';
import { Configuration, SpeakersApi, ChannelsApi, PlaylistsApi, MediaApi, TranscriptsApi, SearchApi, PlaylistKind, PlaylistCategory } from '@ieasybooks/faqieh';

const BIG = 9007199254740993n;
const config = new Configuration({ basePath: process.env.FAQIEH_TEST_URL });
const speakers = new SpeakersApi(config);
const first = await speakers.listSpeakers();
assert.equal(first.data[0].id, BIG);
assert.equal(first.data[0].name, 'العلم');
assert.equal(first.data[0].bio, null);
const second = await speakers.listSpeakers({ page: first.pagination.nextPage });
assert.equal(second.data[0].id, BIG + 1n);
assert.equal(second.pagination.nextPage, null);
assert.equal((await speakers.getSpeaker({ id: BIG })).data.id, BIG);
const channels = new ChannelsApi(config);
assert.equal((await channels.listChannels()).data[0].id, BIG);
assert.equal((await channels.getChannel({ id: BIG })).data.id, BIG);
const playlists = new PlaylistsApi(config);
const unfiltered = await playlists.listPlaylists();
assert.equal(unfiltered.data[0].id, BIG);
assert.equal(unfiltered.data[0].kind, null);
assert.equal(unfiltered.data[0].category, null);
assert.equal(unfiltered.data[1].kind, 'future_kind');
assert.equal(unfiltered.data[1].category, 'future_category');
assert.equal((await playlists.getPlaylist({ id: BIG })).data.kind, null);
const filteredPlaylists = await playlists.listPlaylists({ kind: PlaylistKind.Course, category: PlaylistCategory.FiqhGeneral, locale: 'en' });
assert.equal(filteredPlaylists.data[0].kind, 'course');
assert.equal(filteredPlaylists.data[0].kindLabel, 'Courses & explanations');
assert.equal(filteredPlaylists.data[0].category, 'fiqh_general');
assert.equal(filteredPlaylists.data[0].categoryLabel, 'General & Comparative Fiqh');
const media = new MediaApi(config);
assert.equal((await media.listMedia()).data[0].id, BIG);
assert.equal((await media.listMedia({ kind: PlaylistKind.Course, category: PlaylistCategory.FiqhGeneral })).data[0].id, BIG);
assert.equal((await media.getMedium({ id: BIG })).data.id, BIG);
for (const status of [404, 429]) {
  await assert.rejects(speakers.getSpeaker({ id: status }), error => error.response.status === status);
}
const search = await new SearchApi(config).search({
  q: 'العلم',
  speakerIds: [42, 43],
  kinds: [PlaylistKind.Course, PlaylistKind.Qa],
  categories: [PlaylistCategory.FiqhGeneral, PlaylistCategory.Aqeedah],
  publishedFrom: '2026-01-02',
  facets: true,
  locale: 'en',
});
const facets = search.data.playlists.facets;
assert.equal(facets.kinds[0].value, 'course');
assert.equal(facets.kinds[0].label, 'Courses & explanations');
assert.equal(facets.kinds[0].count, 4);
assert.equal(facets.categories[0].value, 'fiqh_general');
assert.equal(facets.categories[0].label, 'General & Comparative Fiqh');
assert.equal(facets.categories[0].count, 2);
const transcripts = new TranscriptsApi(config);
assert.equal((await transcripts.listTranscripts({ mediumId: 42 })).data[0].language, 'ar');
const transcript = await transcripts.getTranscript({ mediumId: 42, language: 'ar' });
assert.equal(transcript.data.segments[0].id, BIG);
assert.equal(transcript.data.segments[0].startTime, 1.5);
const next = await transcripts.getTranscript({ mediumId: 42, language: 'ar', page: transcript.pagination.nextPage });
assert.equal(next.data.segments[0].id, BIG + 1n);
assert.equal(next.pagination.nextPage, null);
for (const format of ['txt', 'srt', 'pdf']) {
  const response = await transcripts.downloadTranscriptRaw({ mediumId: 42, language: 'ar', format });
  assert.equal(response.raw.status, 200);
  const bytes = Buffer.from(await (await response.value()).arrayBuffer());
  assert.deepEqual(bytes, format === 'pdf' ? Buffer.from('%PDF-1.7\n\x80\xff\x00\n%%EOF\n', 'latin1') : Buffer.from('العلم\n'));
}
const pending = await transcripts.downloadTranscriptRaw({ mediumId: 202, language: 'ar', format: 'pdf' });
assert.equal(pending.raw.status, 202);
assert.equal((await pending.raw.json()).status, 'preparing');
