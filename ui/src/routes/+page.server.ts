import type { PageServerLoad } from './$types';
import { parse } from 'csv-parse/sync';
import type { Ticket } from '$lib/model/ticket';
import { env } from '$env/dynamic/private';

export const load: PageServerLoad = async ({}) => {
	const ticket_path = env.TICKET_PATH ?? 'tickets.csv';
	const ticket_file = await import(`../../${ticket_path}?raw`).then((r) => r.default);
	const tickets: Ticket[] = parse(ticket_file, { columns: true }).map((row: any) => ({
		iid: row['Issue ID'],
		title: row['Title'],
		description: row['Description']
	}));
	return { tickets };
};
