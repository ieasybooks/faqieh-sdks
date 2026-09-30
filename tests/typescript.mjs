import assert from 'node:assert/strict';
import { Configuration, SpeakersApi, ChannelsApi, PlaylistsApi, MediaApi, TranscriptsApi, SearchApi } from '@ieasybooks/faqieh';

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
for (const [api, collection, single] of [[new ChannelsApi(config), 'listChannels', 'getChannel'], [new PlaylistsApi(config), 'listPlaylists', 'getPlaylist'], [new MediaApi(config), 'listMedia', 'getMedium']]) {
  assert.equal((await api[collection]()).data[0].id, BIG);
  assert.equal((await api[single]({ id: BIG })).data.id, BIG);
}
for (const status of [404, 429]) {
  await assert.rejects(speakers.getSpeaker({ id: status }), error => error.response.status === status);
}
await new SearchApi(config).search({ q: 'العلم', speakerIds: [42, 43], publishedFrom: '2026-01-02' });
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
