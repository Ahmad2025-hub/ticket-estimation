import type { PageServerLoad } from './$types';
import { parse } from 'csv-parse/sync';
import type { Ticket } from '$lib/model/ticket';

export const load: PageServerLoad = async ({}) => {
	const ticket_file = await import('../../../tickets.csv?raw').then((r) => r.default);
	const tickets: Ticket[] = parse(ticket_file, { columns: true })
		.map((row: any) => ({
			iid: row['Issue ID'],
			title: row['Title'],
			description: row['Description']
		}))
		.slice(0, 4);
	return { tickets };
};
