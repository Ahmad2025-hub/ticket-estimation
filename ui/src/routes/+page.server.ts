import type { PageServerLoad } from './$types';
import { promises as fs } from 'fs';
import { parse } from 'csv-parse/sync';
import type { Ticket } from '$lib/model/ticket';
import { env } from '$env/dynamic/private';

export const load: PageServerLoad = async ({}) => {
	const ticket_path = env.TICKET_PATH ?? '../tickets';
	const ticket_file = await fs.readFile(`${ticket_path}.csv`);
	const tickets: Ticket[] = parse(ticket_file, { columns: true }).map((row: any) => ({
		iid: row['Issue ID'],
		title: row['Title'],
		description: row['Description']
	}));
	return { tickets };
};
