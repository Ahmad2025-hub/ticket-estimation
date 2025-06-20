import type { PageServerLoad } from './$types';
import { parse } from 'csv-parse/sync';

type Ticket = {
	'Issue ID': string;
	Title: string;
	Description: string;
};

export const load: PageServerLoad = async ({}) => {
	const ticket_file = await import('../../../tickets.csv?raw').then((r) => r.default);
	const tickets: Ticket[] = parse(ticket_file, { columns: true });
	return { tickets };
};
